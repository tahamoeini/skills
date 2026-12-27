#!/usr/bin/env python3
"""Conservative deduplication for Atlas Research JSON exports."""
from __future__ import annotations

import argparse
import json
import re
import sys
import unicodedata
from collections import defaultdict
from copy import deepcopy
from typing import Any, Dict, List, Optional, Tuple


def normalize_doi(value: Optional[str]) -> Optional[str]:
    if not value:
        return None
    text = str(value).strip()
    text = re.sub(r"^https?://(dx\.)?doi\.org/", "", text, flags=re.I)
    text = re.sub(r"^doi:\s*", "", text, flags=re.I)
    text = text.strip().lower()
    return text or None


def normalize_text(value: Optional[str]) -> str:
    if not value:
        return ""
    text = unicodedata.normalize("NFKC", str(value)).casefold()
    text = "".join(char if char.isalnum() else " " for char in text)
    return " ".join(text.split())


def first_author(record: Dict[str, Any]) -> str:
    authors = record.get("authors") or []
    if not authors:
        return ""
    first = authors[0]
    if isinstance(first, dict):
        first = first.get("name") or first.get("display_name") or ""
    return normalize_text(str(first))


def identity_key(record: Dict[str, Any], index: int) -> Tuple[Any, ...]:
    doi = normalize_doi(record.get("doi"))
    if doi:
        return ("doi", doi)
    title = normalize_text(record.get("title"))
    year = record.get("year")
    author = first_author(record)
    if title and year and author:
        return ("metadata", title, str(year), author)
    return ("unique", index)


def merge_exact_group(group: List[Dict[str, Any]]) -> Dict[str, Any]:
    merged = deepcopy(group[0])
    providers = []
    source_urls = []
    record_ids = []
    for record in group:
        provider = record.get("provider")
        if provider and provider not in providers:
            providers.append(provider)
        for url in [record.get("url"), record.get("landing_page_url"), record.get("pdf_url")]:
            if url and url not in source_urls:
                source_urls.append(url)
        record_id = record.get("record_id")
        if record_id and record_id not in record_ids:
            record_ids.append(record_id)
        for key, value in record.items():
            if merged.get(key) in (None, "", [], {}) and value not in (None, "", [], {}):
                merged[key] = value
    merged["providers"] = providers
    merged["source_urls"] = source_urls
    merged["source_record_ids"] = record_ids
    merged["duplicate_record_count"] = len(group)
    return merged


def deduplicate(records: List[Dict[str, Any]]) -> Dict[str, Any]:
    buckets: Dict[Tuple[Any, ...], List[Dict[str, Any]]] = defaultdict(list)
    for index, record in enumerate(records):
        if not isinstance(record, dict):
            continue
        buckets[identity_key(record, index)].append(record)

    unique_records = []
    duplicate_groups = []
    for key, group in buckets.items():
        unique_records.append(merge_exact_group(group))
        if len(group) > 1:
            duplicate_groups.append({
                "match_basis": "exact_doi" if key[0] == "doi" else "exact_title_year_first_author",
                "normalized_key": list(key[1:]),
                "records": group,
            })

    version_buckets: Dict[Tuple[str, str], List[Dict[str, Any]]] = defaultdict(list)
    for record in records:
        if not isinstance(record, dict):
            continue
        title = normalize_text(record.get("title"))
        author = first_author(record)
        year = record.get("year")
        if title and author and year:
            version_buckets[(title, author)].append(record)

    possible_versions = []
    for (title, author), group in version_buckets.items():
        dois = {normalize_doi(record.get("doi")) for record in group if normalize_doi(record.get("doi"))}
        if len(dois) > 1:
            possible_versions.append({
                "match_basis": "same_normalized_title_and_first_author_different_dois",
                "review_required": True,
                "records": group,
            })

    return {
        "schema_version": "1.0.0",
        "input_record_count": len(records),
        "unique_record_count": len(unique_records),
        "exact_duplicate_group_count": len(duplicate_groups),
        "possible_version_group_count": len(possible_versions),
        "unique_records": unique_records,
        "duplicate_groups": duplicate_groups,
        "possible_versions_for_manual_review": possible_versions,
        "limitations": [
            "Only strong exact matches are merged; fuzzy matches are not merged.",
            "Records with different DOIs are preserved and may represent versions, editions, or distinct works.",
            "Review possible-version groups manually before citing or excluding records.",
        ],
    }


def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", help="JSON file produced by federated_search.py")
    parser.add_argument("--output", default="-", help="Output JSON path or - for stdout")
    args = parser.parse_args(argv)
    try:
        with open(args.input, "r", encoding="utf-8") as handle:
            payload = json.load(handle)
    except (OSError, json.JSONDecodeError) as exc:
        print("Unable to read input JSON: " + str(exc), file=sys.stderr)
        return 2
    records = payload.get("records") if isinstance(payload, dict) else None
    if not isinstance(records, list):
        print("Input must contain a top-level records array.", file=sys.stderr)
        return 2
    result = deduplicate(records)
    output = json.dumps(result, ensure_ascii=False, indent=2) + "\n"
    if args.output == "-":
        sys.stdout.write(output)
    else:
        try:
            with open(args.output, "x", encoding="utf-8", newline="") as handle:
                handle.write(output)
        except OSError:
            print("Unable to create new output file", file=sys.stderr)
            return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
