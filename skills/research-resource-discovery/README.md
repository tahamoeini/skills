# Atlas Research — Research Resource Discovery & Intelligence

A portable AI Agent Skill for broad, traceable discovery of academic, scientific, technical, policy, business, market, patent, book, dataset, and institutional resources.

**Find the knowledge. Trace the evidence. Verify the source.**

## What it does

- Plans topic-specific searches across available search engines, academic indexes, specialist directories, repositories, public APIs, and connected tools.
- Generates multilingual synonyms, Boolean queries, controlled-vocabulary terms, and identifier searches.
- Discovers preprints, working papers, theses, books, reports, standards, patents, datasets, company records, and grey literature.
- Expands from seed sources through references, citations, authors, institutions, projects, and related works.
- Separates bibliographic identity, peer-review status, access status, reuse rights, relevance, and methodological quality.
- Maintains a search-coverage ledger and source provenance.
- Provides optional Python utilities for supported public metadata APIs, conservative deduplication, and registry validation.

It does **not** promise to search every database or find every publication. Access and tool availability vary by environment, provider, country, institution, and terms of service.

## Install

Copy this complete research-resource-discovery directory into the skill directory supported by your agent. The required entry point is SKILL.md. References, templates, scripts, tests, and evaluation cases are supporting material.

## Optional API search

The federated search utility uses only Python's standard library and does not require third-party packages.

~~~bash
python scripts/federated_search.py --allow-network --query "organizational learning and artificial intelligence"
~~~

Select providers and result limits:

~~~bash
python scripts/federated_search.py --allow-network \
  --query "dynamic capabilities artificial intelligence" \
  --providers openalex,crossref,semantic_scholar,europe_pmc,arxiv,datacite \
  --limit 25 \
  --format json \
  --output results.json
~~~

The utility currently has adapters for OpenAlex, Crossref, Semantic Scholar, Europe PMC, PubMed, arXiv, and DataCite. Provider failures are reported independently; one failed service does not invalidate successful results from others.

Optional credentials are read only from explicitly named environment variables:

| Environment variable | Purpose |
|---|---|
| OPENALEX_API_KEY | Optional OpenAlex API key for higher usage allowances |
| SEMANTIC_SCHOLAR_API_KEY | Optional Semantic Scholar API key |
| NCBI_API_KEY | Optional NCBI E-utilities API key |
| NCBI_EMAIL | Optional registered developer contact for NCBI E-utilities |
| NCBI_TOOL | Registered NCBI tool name; defaults to AtlasResearchDiscovery |

Use --email to provide a contact address where a provider recommends one (for example, Crossref's polite pool). NCBI uses the separate NCBI_EMAIL and NCBI_TOOL environment variables for registered developer/tool identification; do not substitute an end user's email. Do not put keys in command history, source files, exported records, or chat messages. Credential discovery in files, including dotenv configuration, is prohibited.

Examples:

~~~bash
# Query only Crossref and OpenAlex
python scripts/federated_search.py --allow-network --query "fintech platform innovation" --providers openalex,crossref

# Export JSON, then produce a conservative duplicate report
python scripts/federated_search.py --allow-network --query "AI-enabled work" --output results.json
python scripts/deduplicate_records.py results.json --output deduplicated.json

# Validate the bundled source registry
python scripts/validate_registry.py
~~~

The script retrieves metadata, not necessarily full text. It does not scrape Google Scholar, bypass access controls, or guarantee that returned records are peer reviewed.

## Package layout

~~~text
research-resource-discovery/
├── SKILL.md
├── README.md
├── CHANGELOG.md
├── references/
│   ├── source-registry.json
│   ├── source-registry-guide.md
│   ├── api-integration.md
│   ├── search-methodology.md
│   ├── search-workflow.md
│   ├── verification-and-access.md
│   └── systematic-search-reporting.md
├── scripts/
│   ├── federated_search.py
│   ├── deduplicate_records.py
│   └── validate_registry.py
├── templates/
│   ├── search-plan.md
│   ├── search-log.csv
│   ├── source-ledger.csv
│   ├── evidence-matrix.csv
│   └── discovery-report.md
├── evals/
│   └── test-cases.md
└── tests/
    ├── test_federated_search.py
    ├── test_deduplicate_records.py
    └── test_validate_registry.py
~~~

## Requirements and limitations

- Python 3.9+ for the optional scripts.
- Network access is required for live API queries.
- Provider quotas, authentication, API schemas, and terms can change. Recheck official documentation before production use.
- Search-engine interfaces and subscription databases are accessed only through tools and accounts actually available to the agent.
- Public metadata does not grant rights to redistribute the associated full text.
- This package is beta. Its test suite validates local parsing, normalization, and registry behavior; it does not certify search completeness or provider uptime.

## Attribution

**TAHA GENERATED** — authored and maintained by Taha. AI assistance may be used. The skill's version and maturity status are documented in SKILL.md and CHANGELOG.md.


The network helper bounds each response at 16 MiB and makes limited retries for transient errors; retry delays respect numeric or HTTP-date Retry-After within a 60-second cap. Network tests use fixtures, not live API calls. Search queries and provider-required credentials are sent to selected providers (NCBI may use a query parameter for its registered API key); avoid private data in queries. The local source registry is a discovery map, not a current guarantee of provider access.

The CLI requires explicit `--allow-network` after reviewing the query, chosen providers and configured provider identities. Requests are HTTPS-only to the seven implemented provider hosts; redirects fail closed. Use a fresh output path: existing files are never overwritten. Spreadsheet CSV exports escape untrusted formula-like text; JSON preserves the original metadata.
