# Public API integration notes

**Reviewed:** 2026-12-17  
**Implementation:** Python standard library; optional adapters in scripts/federated_search.py.

## Supported adapters

| Provider | Endpoint / documentation | Access notes | Adapter behavior |
|---|---|---|---|
| OpenAlex | [API reference](https://help.openalex.org/api/) | Free basic use; a free API key increases usage allowance. Check current usage/pricing and query rules. | Searches works and normalizes title, DOI, authors, venue, abstract, citations, and OA location when present. |
| Crossref | [REST API access](https://www.crossref.org/documentation/retrieve-metadata/rest-api/access-and-authentication/) | Public API requires no signup. Include a real mailto contact for the polite pool; cache and back off on 429. | Searches bibliographic metadata; Crossref records do not prove peer review or full-text access. |
| Semantic Scholar | [Academic Graph API](https://api.semanticscholar.org/api-docs) | API key is sent in the x-api-key header. Unkeyed use may be subject to shared limits. | Searches papers and returns requested metadata, citations, references, and OA PDF URL when available. |
| Europe PMC | [REST service](https://dev.europepmc.org/RestfulWebService) | Public REST service; result type and source coverage vary. | Searches life-sciences literature and preprints; can return abstract and full-text links. |
| NCBI PubMed | [E-utilities](https://eutilities.github.io/site/) and [usage guidelines](https://eutilities.github.io/site/API_Key/usageandkey/) | No key is required for basic use; NCBI documents a 3 requests/second default and higher limits with an API key. Respect tool/email identification and batch requests. | Uses ESearch followed by ESummary; returns bibliographic metadata, not a complete article body. |
| arXiv | [API user manual](https://github.com/arXiv/arxiv-docs/blob/develop/source/help/api/user-manual.md) | Public Atom API. arXiv asks clients to wait at least three seconds between consecutive API calls and to keep requests modest. | Searches preprints; labels records as preprints and captures abstract, authors, dates, and PDF link. |
| DataCite | [REST API](https://support.datacite.org/docs/rest-api) | Public metadata API requires no authentication for retrieval; member API is for authenticated record management. Include an identifying User-Agent/contact for frequent use. | Searches DOI metadata for research outputs, datasets, software, and other registered objects. |

## Other important services

These services are in the source registry but are not all implemented as direct adapters in this release:

- **OpenAIRE Graph:** public Graph API for research products, organizations, projects, persons, and data sources. Current documentation distinguishes stable V3 parameter-based queries and V4 filter-based queries; check current version and rate limits before adding an adapter. See [access](https://graph.openaire.eu/docs/access/) and [Graph API](https://graph.openaire.eu/docs/apis/graph-api/).
- **CORE:** API access requires registration for an API key. Use its search interface or authorized API when configured; do not assume anonymous API access. See [CORE API](https://core.ac.uk/services/api).
- **DOAJ:** journal/article discovery and public data feeds are available. API keys are generally issued to publishers or approved integrators; use its public search, CSV, Atom, or OAI-PMH routes as permitted. See [DOAJ](https://doaj.org/) and [metadata help](https://doaj.org/docs/faq/).
- **OpenCitations:** public citation APIs can support forward/backward citation discovery by persistent identifiers. See [Index REST API](https://api.opencitations.net/index/v2/).
- **ROR:** public organization registry API; no registration is currently required, but rate limits apply. See [API documentation](https://ror.readme.io/docs/rest-api).
- **Unpaywall:** free DOI-level open-access lookup requires a valid email parameter. Its /v2/search endpoint was retired on 2026-09-18; do not call it for search. See [REST API](https://unpaywall.org/products/api).

## Credential handling

The adapter reads only these environment variables:

- OPENALEX_API_KEY
- SEMANTIC_SCHOLAR_API_KEY
- NCBI_API_KEY
- NCBI_EMAIL (registered developer contact for NCBI E-utilities; optional)
- NCBI_TOOL (registered tool name for NCBI E-utilities; defaults to AtlasResearchDiscovery)

A general contact address can be passed explicitly with --email for providers such as Crossref and OpenAlex; it is not used as the NCBI developer email. Do not hardcode secrets, place them in source control, print them, or write them into result provenance. The script reads only the named environment variables and never discovers credentials in files, including dotenv configuration.

## Operational behavior

- Requests are sequential by default to avoid stressing public services.
- The script sets an identifying User-Agent and JSON/XML Accept headers.
- It uses bounded retries for transient HTTP errors and respects Retry-After where available.
- Provider errors are isolated: one API failure does not erase results from other providers.
- The result records include provider and retrieval time, but do not store credential-bearing request URLs.
- Search result limits are per provider and are clamped to provider-supported limits where known.
- The script does not crawl full text, download PDFs, or bypass authentication.
- Provider schemas and quotas change. Semantic Scholar's paper search accepts plain-text queries rather than general Boolean syntax. Crossref's bibliographic query is relevance matching, not a general database Boolean parser. The script sends the same query string to each adapter; for cross-provider runs prefer plain text, and run precise Boolean strategies separately with provider-specific syntax. Verify official documentation before production deployment.

## Example

~~~bash
python scripts/federated_search.py --allow-network \
  --query '"AI-enabled work" AND organizational learning' \
  --providers openalex,crossref,semantic_scholar,europe_pmc,arxiv,datacite \
  --limit 30 \
  --email research-contact@example.org \
  --output results.json
~~~

Use a real monitored contact address if a provider requests one. The example address is a placeholder and must not be used as a credential or contact identity.

The CLI requires explicit `--allow-network` after reviewing the query, chosen providers and configured provider identities. Requests are HTTPS-only to the seven implemented provider hosts; redirects fail closed. Use a fresh output path: existing files are never overwritten. Spreadsheet CSV exports escape untrusted formula-like text; JSON preserves the original metadata.
