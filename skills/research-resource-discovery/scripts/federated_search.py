#!/usr/bin/env python3
"""Federated metadata search across selected public scholarly APIs.

Python 3.9+, standard library only. This retrieves metadata, not necessarily full text.
API credentials are read only from explicitly named environment variables.
"""
from __future__ import annotations

import argparse
import csv
import datetime as dt
from email.utils import parsedate_to_datetime
import json
import math
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from typing import Any, Callable, Dict, List, Optional, Tuple

VERSION = "0.2.0"
USER_AGENT = "AtlasResearchDiscovery/0.2.0 (+https://github.com/tahamoeini/skills)"
TRANSIENT_HTTP = {429, 500, 502, 503, 504}
# Only the implemented public API endpoints may receive queries or credentials.
PROVIDER_HOSTS = frozenset({
    "api.openalex.org", "api.crossref.org", "api.semanticscholar.org",
    "www.ebi.ac.uk", "eutils.ncbi.nlm.nih.gov", "export.arxiv.org",
    "api.datacite.org",
})


class ProviderError(Exception):
    """A provider-specific failure safe to report without exposing request credentials."""


def utc_now() -> str:
    return dt.datetime.now(dt.timezone.utc).replace(microsecond=0).isoformat()


def clean_doi(value: Optional[str]) -> Optional[str]:
    if not value:
        return None
    doi = str(value).strip()
    doi = re.sub(r"^https?://(dx\.)?doi\.org/", "", doi, flags=re.I)
    doi = re.sub(r"^doi:\s*", "", doi, flags=re.I)
    return doi.strip().lower() or None


def year_from_value(value: Any) -> Optional[int]:
    if value is None:
        return None
    if isinstance(value, int):
        return value
    match = re.search(r"\b(18|19|20|21)\d{2}\b", str(value))
    return int(match.group(0)) if match else None


def year_from_date_parts(value: Any) -> Optional[int]:
    if not isinstance(value, dict):
        return year_from_value(value)
    date_parts = value.get("date-parts") or value.get("dateParts")
    if isinstance(date_parts, list) and date_parts and isinstance(date_parts[0], list) and date_parts[0]:
        try:
            return int(date_parts[0][0])
        except (TypeError, ValueError):
            return None
    return year_from_value(value.get("date-time") or value.get("dateTime"))


def reconstruct_abstract(inverted: Any) -> Optional[str]:
    if not isinstance(inverted, dict):
        return None
    words: Dict[int, str] = {}
    for token, positions in inverted.items():
        if not isinstance(positions, list):
            continue
        for position in positions:
            try:
                words[int(position)] = str(token)
            except (TypeError, ValueError):
                continue
    return " ".join(words[index] for index in sorted(words)) or None


def make_record(
    provider: str,
    title: Optional[str],
    authors: Optional[List[str]] = None,
    year: Optional[int] = None,
    document_type: Optional[str] = None,
    doi: Optional[str] = None,
    url: Optional[str] = None,
    landing_page_url: Optional[str] = None,
    pdf_url: Optional[str] = None,
    venue: Optional[str] = None,
    publisher: Optional[str] = None,
    abstract: Optional[str] = None,
    citation_count: Optional[int] = None,
    open_access: Optional[bool] = None,
    license_name: Optional[str] = None,
    record_id: Optional[str] = None,
    publication_date: Optional[str] = None,
    peer_review_status: str = "unknown",
    version_status: str = "unknown",
    identifiers: Optional[Dict[str, Any]] = None,
) -> Dict[str, Any]:
    doi_value = clean_doi(doi)
    return {
        "record_id": record_id or doi_value or url or "",
        "provider": provider,
        "title": (title or "").strip() or None,
        "authors": [str(author).strip() for author in (authors or []) if str(author).strip()],
        "year": year,
        "publication_date": publication_date,
        "document_type": document_type,
        "peer_review_status": peer_review_status,
        "version_status": version_status,
        "doi": doi_value,
        "url": url or landing_page_url,
        "landing_page_url": landing_page_url or url,
        "pdf_url": pdf_url,
        "venue": venue,
        "publisher": publisher,
        "abstract": (abstract or "").strip() or None,
        "citation_count": citation_count,
        "open_access": open_access,
        "license": license_name,
        "identifiers": identifiers or {},
        "retrieved_at_utc": utc_now(),
        "verification_status": "index_metadata_not_independent_verification",
    }


def user_agent(email: Optional[str]) -> str:
    if email:
        return USER_AGENT + " (mailto:" + email + ")"
    return USER_AGENT


class RejectRedirects(urllib.request.HTTPRedirectHandler):
    """Never forward a credential-bearing request to a redirect destination."""

    def redirect_request(self, req, fp, code, msg, headers, newurl):
        raise ProviderError("Provider redirect refused; verify the documented endpoint")


def validate_provider_url(url: str) -> None:
    try:
        parsed = urllib.parse.urlsplit(url)
        valid = (
            parsed.scheme == "https"
            and parsed.hostname in PROVIDER_HOSTS
            and parsed.port in (None, 443)
            and parsed.username is None
            and parsed.password is None
            and not parsed.fragment
        )
    except (ValueError, UnicodeError):
        valid = False
    if not valid:
        raise ProviderError("Request destination is not an approved HTTPS provider")


def fetch_bytes(
    url: str,
    headers: Optional[Dict[str, str]] = None,
    timeout: int = 25,
    retries: int = 2,
) -> bytes:
    validate_provider_url(url)
    opener = urllib.request.build_opener(RejectRedirects())
    request_headers = {
        "User-Agent": USER_AGENT,
        "Accept": "application/json, application/atom+xml, application/xml, text/xml;q=0.9, */*;q=0.5",
    }
    if headers:
        request_headers.update(headers)
    for attempt in range(retries + 1):
        request = urllib.request.Request(url, headers=request_headers, method="GET")
        try:
            with opener.open(request, timeout=timeout) as response:
                payload = response.read(16 * 1024 * 1024 + 1)
                if len(payload) > 16 * 1024 * 1024:
                    raise ProviderError("Provider response exceeds 16 MiB limit")
                return payload
        except urllib.error.HTTPError as exc:
            status = int(exc.code)
            retry_after = exc.headers.get("Retry-After") if exc.headers else None
            if status in TRANSIENT_HTTP and attempt < retries:
                try:
                    wait = min(60.0, max(1.0, float(retry_after))) if retry_after else float(2 ** attempt)
                except (TypeError, ValueError):
                    try:
                        when = parsedate_to_datetime(retry_after)
                        if when.tzinfo is None:
                            when = when.replace(tzinfo=dt.timezone.utc)
                        wait = min(60.0, max(1.0, (when - dt.datetime.now(dt.timezone.utc)).total_seconds()))
                    except (TypeError, ValueError, OverflowError):
                        wait = float(2 ** attempt)
                time.sleep(wait)
                continue
            raise ProviderError("HTTP " + str(status) + " from provider") from None
        except (urllib.error.URLError, TimeoutError, OSError) as exc:
            if attempt < retries:
                time.sleep(float(2 ** attempt))
                continue
            label = exc.__class__.__name__
            raise ProviderError("Network error: " + label) from None
    raise ProviderError("Request failed after retries")


def build_url(base: str, params: Dict[str, Any]) -> str:
    query = urllib.parse.urlencode({key: value for key, value in params.items() if value is not None}, doseq=True)
    return base + ("?" + query if query else "")


def fetch_json(
    base: str,
    params: Dict[str, Any],
    headers: Optional[Dict[str, str]] = None,
    timeout: int = 25,
    retries: int = 2,
) -> Dict[str, Any]:
    raw = fetch_bytes(build_url(base, params), headers=headers, timeout=timeout, retries=retries)
    try:
        payload = json.loads(raw.decode("utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError):
        raise ProviderError("Provider returned invalid JSON") from None
    if not isinstance(payload, dict):
        raise ProviderError("Provider returned an unexpected JSON structure")
    return payload


def fetch_xml(
    base: str,
    params: Dict[str, Any],
    headers: Optional[Dict[str, str]] = None,
    timeout: int = 25,
    retries: int = 2,
) -> ET.Element:
    raw = fetch_bytes(build_url(base, params), headers=headers, timeout=timeout, retries=retries)
    try:
        return ET.fromstring(raw)
    except ET.ParseError:
        raise ProviderError("Provider returned invalid XML") from None


def search_openalex(query: str, limit: int, email: Optional[str], timeout: int) -> List[Dict[str, Any]]:
    params: Dict[str, Any] = {
        "search": query,
        "per_page": min(limit, 100),
        "select": "id,doi,display_name,publication_year,publication_date,type,authorships,primary_location,best_oa_location,open_access,cited_by_count,abstract_inverted_index,ids",
        "mailto": email,
    }
    key = os.environ.get("OPENALEX_API_KEY")
    if key:
        params["api_key"] = key
    data = fetch_json("https://api.openalex.org/works", params, headers={"User-Agent": user_agent(email)}, timeout=timeout)
    records = []
    for item in data.get("results", []):
        authors = []
        for authorship in item.get("authorships") or []:
            author = (authorship or {}).get("author") or {}
            if author.get("display_name"):
                authors.append(author["display_name"])
        best = item.get("best_oa_location") or {}
        primary = item.get("primary_location") or {}
        source = primary.get("source") or {}
        oa = item.get("open_access") or {}
        records.append(make_record(
            "openalex",
            item.get("display_name"),
            authors=authors,
            year=year_from_value(item.get("publication_year")),
            document_type=item.get("type"),
            doi=item.get("doi"),
            url=item.get("id"),
            landing_page_url=best.get("landing_page_url") or primary.get("landing_page_url") or item.get("id"),
            pdf_url=best.get("pdf_url"),
            venue=source.get("display_name"),
            abstract=reconstruct_abstract(item.get("abstract_inverted_index")),
            citation_count=item.get("cited_by_count"),
            open_access=oa.get("is_oa"),
            record_id=item.get("id"),
            publication_date=item.get("publication_date"),
            identifiers=item.get("ids") or {},
        ))
    return records


def search_crossref(query: str, limit: int, email: Optional[str], timeout: int) -> List[Dict[str, Any]]:
    params: Dict[str, Any] = {"query.bibliographic": query, "rows": min(limit, 1000)}
    if email:
        params["mailto"] = email
    data = fetch_json(
        "https://api.crossref.org/works",
        params,
        headers={"User-Agent": user_agent(email)},
        timeout=timeout,
    )
    items = (data.get("message") or {}).get("items") or []
    records = []
    for item in items:
        authors = []
        for author in item.get("author") or []:
            name = " ".join(part for part in [author.get("given"), author.get("family")] if part)
            if name:
                authors.append(name)
        date_value = item.get("published-print") or item.get("published-online") or item.get("issued")
        title = (item.get("title") or [None])[0]
        venue = (item.get("container-title") or [None])[0]
        records.append(make_record(
            "crossref",
            title,
            authors=authors,
            year=year_from_date_parts(date_value),
            document_type=item.get("type"),
            doi=item.get("DOI"),
            url=item.get("URL"),
            landing_page_url=item.get("URL"),
            venue=venue,
            publisher=item.get("publisher"),
            abstract=item.get("abstract"),
            citation_count=item.get("is-referenced-by-count"),
            record_id=item.get("DOI"),
            publication_date=str((date_value or {}).get("date-time") or "") or None,
            identifiers={"issn": item.get("ISSN"), "isbn": item.get("ISBN")},
        ))
    return records


def search_semantic_scholar(query: str, limit: int, timeout: int) -> List[Dict[str, Any]]:
    fields = "title,authors,year,abstract,venue,publicationDate,externalIds,openAccessPdf,url,citationCount,referenceCount,publicationTypes"
    params = {"query": query, "limit": min(limit, 100), "fields": fields}
    headers = {}
    key = os.environ.get("SEMANTIC_SCHOLAR_API_KEY")
    if key:
        headers["x-api-key"] = key
    data = fetch_json(
        "https://api.semanticscholar.org/graph/v1/paper/search",
        params,
        headers=headers,
        timeout=timeout,
    )
    records = []
    for item in data.get("data") or []:
        authors = [author.get("name") for author in item.get("authors") or [] if author.get("name")]
        external = item.get("externalIds") or {}
        oa = item.get("openAccessPdf") or {}
        publication_types = item.get("publicationTypes") or []
        records.append(make_record(
            "semantic_scholar",
            item.get("title"),
            authors=authors,
            year=year_from_value(item.get("year")),
            document_type=", ".join(publication_types) or None,
            doi=external.get("DOI"),
            url=item.get("url"),
            landing_page_url=item.get("url"),
            pdf_url=oa.get("url"),
            venue=item.get("venue"),
            abstract=item.get("abstract"),
            citation_count=item.get("citationCount"),
            open_access=True if oa.get("url") else None,
            record_id=item.get("paperId"),
            publication_date=item.get("publicationDate"),
            identifiers={"paperId": item.get("paperId"), "corpusId": item.get("corpusId"), "externalIds": external},
        ))
    return records


def search_europe_pmc(query: str, limit: int, timeout: int) -> List[Dict[str, Any]]:
    data = fetch_json(
        "https://www.ebi.ac.uk/europepmc/webservices/rest/search",
        {"query": query, "format": "json", "pageSize": min(limit, 100), "resultType": "core"},
        timeout=timeout,
    )
    records = []
    for item in (data.get("resultList") or {}).get("result") or []:
        doi = item.get("doi")
        pmcid = item.get("pmcid")
        pmid = item.get("pmid")
        full_urls = ((item.get("fullTextUrlList") or {}).get("fullTextUrl") or [])
        pdf_url = None
        landing = None
        for link in full_urls:
            candidate = link.get("url")
            if not candidate:
                continue
            style = str(link.get("documentStyle") or "").lower()
            if "pdf" in style or str(candidate).lower().endswith(".pdf"):
                pdf_url = candidate
            elif not landing:
                landing = candidate
        if not landing:
            landing = ("https://europepmc.org/article/MED/" + str(pmid)) if pmid else None
        records.append(make_record(
            "europe_pmc",
            item.get("title"),
            authors=[item.get("authorString")] if item.get("authorString") else [],
            year=year_from_value(item.get("firstPublicationDate") or item.get("pubYear")),
            document_type=", ".join((item.get("pubTypeList") or {}).get("pubType") or []) or None,
            doi=doi,
            url=landing,
            landing_page_url=landing,
            pdf_url=pdf_url,
            venue=item.get("journalTitle"),
            abstract=item.get("abstractText"),
            citation_count=item.get("citedByCount"),
            open_access=True if item.get("isOpenAccess") == "Y" else None,
            record_id=pmcid or pmid or doi,
            publication_date=item.get("firstPublicationDate"),
            identifiers={"pmid": pmid, "pmcid": pmcid, "source": item.get("source")},
        ))
    return records


def search_pubmed(query: str, limit: int, timeout: int) -> List[Dict[str, Any]]:
    common: Dict[str, Any] = {
        "db": "pubmed",
        "tool": os.environ.get("NCBI_TOOL", "AtlasResearchDiscovery"),
        "retmode": "json",
    }
    ncbi_email = os.environ.get("NCBI_EMAIL")
    if ncbi_email:
        common["email"] = ncbi_email
    api_key = os.environ.get("NCBI_API_KEY")
    if api_key:
        common["api_key"] = api_key
    search_params = dict(common)
    search_params.update({"term": query, "retmax": min(limit, 200)})
    search_data = fetch_json("https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi", search_params, timeout=timeout)
    ids = ((search_data.get("esearchresult") or {}).get("idlist") or [])
    if not ids:
        return []
    time.sleep(0.12 if api_key else 0.34)
    summary_params = dict(common)
    summary_params.update({"id": ",".join(ids), "retmax": len(ids)})
    summary_data = fetch_json("https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi", summary_params, timeout=timeout)
    result = summary_data.get("result") or {}
    records = []
    for uid in result.get("uids") or ids:
        item = result.get(uid) or {}
        doi = None
        for article_id in item.get("articleids") or []:
            if article_id.get("idtype") == "doi":
                doi = article_id.get("value")
                break
        authors = [author.get("name") for author in item.get("authors") or [] if author.get("name")]
        pmid = item.get("uid") or uid
        url = "https://pubmed.ncbi.nlm.nih.gov/" + str(pmid) + "/"
        records.append(make_record(
            "pubmed",
            item.get("title"),
            authors=authors,
            year=year_from_value(item.get("pubdate")),
            document_type=item.get("pubtype", [None])[0] if item.get("pubtype") else None,
            doi=doi,
            url=url,
            landing_page_url=url,
            venue=item.get("fulljournalname") or item.get("source"),
            record_id=str(pmid),
            publication_date=item.get("pubdate"),
            identifiers={"pmid": str(pmid)},
        ))
    return records


def search_arxiv(query: str, limit: int, timeout: int) -> List[Dict[str, Any]]:
    data = fetch_xml(
        "https://export.arxiv.org/api/query",
        {"search_query": "all:" + query, "start": 0, "max_results": min(limit, 100)},
        headers={"User-Agent": USER_AGENT, "Accept": "application/atom+xml"},
        timeout=timeout,
    )
    ns = {"atom": "http://www.w3.org/2005/Atom", "arxiv": "http://arxiv.org/schemas/atom"}
    records = []
    for entry in data.findall("atom:entry", ns):
        title = entry.findtext("atom:title", default="", namespaces=ns).replace("\n", " ").strip()
        abstract = entry.findtext("atom:summary", default="", namespaces=ns).replace("\n", " ").strip()
        authors = [node.text for node in entry.findall("atom:author/atom:name", ns) if node.text]
        published = entry.findtext("atom:published", default=None, namespaces=ns)
        entry_id = entry.findtext("atom:id", default=None, namespaces=ns)
        pdf_url = None
        for link in entry.findall("atom:link", ns):
            if link.attrib.get("title") == "pdf" or link.attrib.get("type") == "application/pdf":
                pdf_url = link.attrib.get("href")
        records.append(make_record(
            "arxiv",
            title,
            authors=authors,
            year=year_from_value(published),
            document_type="preprint",
            url=entry_id,
            landing_page_url=entry_id,
            pdf_url=pdf_url,
            abstract=abstract,
            record_id=entry_id,
            publication_date=published,
            peer_review_status="not_established_preprint",
            version_status="preprint",
            identifiers={"arxiv_id": entry_id},
        ))
    return records


def search_datacite(query: str, limit: int, email: Optional[str], timeout: int) -> List[Dict[str, Any]]:
    headers = {"User-Agent": user_agent(email)}
    data = fetch_json(
        "https://api.datacite.org/dois",
        {"query": query, "page[size]": min(limit, 100)},
        headers=headers,
        timeout=timeout,
    )
    records = []
    for item in data.get("data") or []:
        attrs = item.get("attributes") or {}
        titles = attrs.get("titles") or []
        creators = attrs.get("creators") or []
        authors = []
        for creator in creators:
            name = creator.get("name")
            if name:
                authors.append(name)
        resource_type = attrs.get("types") or {}
        descriptions = attrs.get("descriptions") or []
        abstract = next((desc.get("description") for desc in descriptions if desc.get("descriptionType") == "Abstract"), None)
        rights = attrs.get("rightsList") or []
        license_name = next((right.get("rights") for right in rights if right.get("rights")), None)
        doi = attrs.get("doi") or item.get("id")
        url = attrs.get("url")
        records.append(make_record(
            "datacite",
            (titles[0].get("title") if titles else None),
            authors=authors,
            year=year_from_value(attrs.get("publicationYear")),
            document_type=resource_type.get("resourceTypeGeneral") or resource_type.get("resourceType"),
            doi=doi,
            url=url,
            landing_page_url=url,
            publisher=attrs.get("publisher"),
            abstract=abstract,
            license_name=license_name,
            record_id=doi,
            publication_date=attrs.get("publicationYear"),
            identifiers={"datacite_id": item.get("id"), "relatedIdentifiers": attrs.get("relatedIdentifiers") or []},
        ))
    return records


PROVIDERS: Dict[str, Callable[..., List[Dict[str, Any]]]] = {
    "openalex": search_openalex,
    "crossref": search_crossref,
    "semantic_scholar": search_semantic_scholar,
    "europe_pmc": search_europe_pmc,
    "pubmed": search_pubmed,
    "arxiv": search_arxiv,
    "datacite": search_datacite,
}


def run_provider(name: str, query: str, limit: int, email: Optional[str], timeout: int) -> Tuple[List[Dict[str, Any]], Dict[str, Any]]:
    started = time.monotonic()
    try:
        if name in {"openalex", "crossref", "datacite"}:
            records = PROVIDERS[name](query, limit, email, timeout)
        elif name == "pubmed":
            records = PROVIDERS[name](query, limit, timeout)
        elif name == "semantic_scholar":
            records = PROVIDERS[name](query, limit, timeout)
        elif name == "europe_pmc":
            records = PROVIDERS[name](query, limit, timeout)
        elif name == "arxiv":
            records = PROVIDERS[name](query, limit, timeout)
        else:
            raise ProviderError("Unknown provider")
        return records, {
            "provider": name,
            "status": "success",
            "records_returned": len(records),
            "elapsed_seconds": round(time.monotonic() - started, 3),
        }
    except ProviderError as exc:
        return [], {
            "provider": name,
            "status": "failed",
            "records_returned": 0,
            "elapsed_seconds": round(time.monotonic() - started, 3),
            "error": str(exc),
        }
    except Exception as exc:
        return [], {
            "provider": name,
            "status": "failed",
            "records_returned": 0,
            "elapsed_seconds": round(time.monotonic() - started, 3),
            "error": "Unexpected adapter error: " + exc.__class__.__name__,
        }


def csv_text(records: List[Dict[str, Any]]) -> str:
    fields = [
        "provider", "title", "authors", "year", "publication_date", "document_type",
        "peer_review_status", "version_status", "doi", "url", "landing_page_url",
        "pdf_url", "venue", "publisher", "abstract", "citation_count", "open_access", "license",
        "identifiers", "record_id", "retrieved_at_utc", "verification_status",
    ]
    from io import StringIO
    output = StringIO()
    writer = csv.DictWriter(output, fieldnames=fields, extrasaction="ignore")
    writer.writeheader()
    for record in records:
        row = dict(record)
        row["authors"] = "; ".join(record.get("authors") or [])
        row["identifiers"] = json.dumps(record.get("identifiers") or {}, ensure_ascii=False)
        # Spreadsheet programs can interpret untrusted metadata as formulas.
        for key, value in row.items():
            if isinstance(value, str) and (
                value.lstrip().startswith(("=", "+", "-", "@"))
                or value.startswith(("\t", "\r", "\n"))
            ):
                row[key] = "'" + value
        writer.writerow(row)
    return output.getvalue()


def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--allow-network", action="store_true", help="Authorize sending the query and configured provider identity/keys to the selected external APIs.")
    parser.add_argument("--query", required=True, help="Research query. For cross-provider runs, prefer plain text; Boolean syntax is not translated for every API.")
    parser.add_argument("--providers", default=",".join(PROVIDERS), help="Comma-separated providers: " + ",".join(PROVIDERS))
    parser.add_argument("--limit", type=int, default=20, help="Maximum records per provider (1-100).")
    parser.add_argument("--email", default=None, help="Optional monitored contact email for providers that request one.")
    parser.add_argument("--timeout", type=int, default=25, help="Per-request timeout in seconds.")
    parser.add_argument("--delay", type=float, default=1.0, help="Delay between providers in seconds.")
    parser.add_argument("--format", choices=("json", "csv"), default="json", help="Output format.")
    parser.add_argument("--output", default="-", help="Output path, or - for stdout.")
    args = parser.parse_args(argv)

    if not args.allow_network:
        parser.error("Explicit --allow-network is required for external API requests")
    if not args.query.strip():
        parser.error("--query cannot be empty")
    if args.limit < 1 or args.limit > 100:
        parser.error("--limit must be between 1 and 100")
    if args.timeout < 1 or not math.isfinite(args.delay) or args.delay < 0:
        parser.error("timeout must be positive and delay cannot be negative")

    selected = [name.strip() for name in args.providers.split(",") if name.strip()]
    unknown = [name for name in selected if name not in PROVIDERS]
    if unknown:
        parser.error("Unknown provider(s): " + ", ".join(unknown))
    if not selected:
        parser.error("Select at least one provider")
    if len(set(selected)) != len(selected):
        parser.error("Select each provider only once")
    if args.output != "-" and os.path.lexists(args.output):
        parser.error("Output already exists; choose a new path")

    all_records: List[Dict[str, Any]] = []
    provider_status = []
    for index, name in enumerate(selected):
        if name == "arxiv":
            time.sleep(max(3.0, args.delay))
        elif index:
            time.sleep(args.delay)
        records, status = run_provider(name, args.query, args.limit, args.email, args.timeout)
        all_records.extend(records)
        provider_status.append(status)

    payload = {
        "schema_version": "1.0.0",
        "tool": "Atlas Research Federated Search",
        "tool_version": VERSION,
        "search": {
            "query": args.query,
            "executed_at_utc": utc_now(),
            "providers_requested": selected,
            "limit_per_provider": args.limit,
            "contact_email_supplied": bool(args.email),
            "provider_status": provider_status,
        },
        "records": all_records,
        "limitations": [
            "Metadata search only; full-text access is not guaranteed.",
            "Provider indexes overlap and have different coverage and ranking.",
            "Records are discovery candidates, not independently verified citations.",
            "Peer-review status is not inferred from index presence or DOI registration.",
        ],
    }

    output = json.dumps(payload, ensure_ascii=False, indent=2) + "\n" if args.format == "json" else csv_text(all_records)
    if args.output == "-":
        sys.stdout.write(output)
    else:
        try:
            with open(args.output, "x", encoding="utf-8", newline="") as handle:
                handle.write(output)
        except OSError:
            print("Unable to create new output file", file=sys.stderr)
            return 2

    succeeded = sum(1 for item in provider_status if item["status"] == "success")
    return 0 if succeeded else 2


if __name__ == "__main__":
    raise SystemExit(main())
