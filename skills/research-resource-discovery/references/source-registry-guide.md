# Source registry and coverage guide

**Registry file:** [source-registry.json](source-registry.json)  
**Registry review date:** 2026-12-17

The JSON registry is a discovery map, not a promise that every listed source is freely accessible, has a public API, or can be automated from every agent. It deliberately distinguishes public search, public metadata APIs, registered/free tiers, institutional subscriptions, and manual/browser access.

## Source categories

| Category | Typical resources | Search objective |
|---|---|---|
| General web search | Google, Bing, DuckDuckGo, Brave | Discover publisher pages, reports, organizations, and material not well indexed elsewhere |
| Scholarly indexes | Google Scholar, Semantic Scholar, OpenAlex, BASE, CORE, Lens, Dimensions | Cross-disciplinary publication discovery |
| DOI and scholarly metadata | Crossref, DataCite, OpenAlex | Resolve identifiers and normalize metadata |
| Open-access discovery | DOAJ, DOAB, OAPEN, CORE, OpenAIRE | Identify journals, books, repositories, and legitimate copies |
| Subject repositories | arXiv, bioRxiv, medRxiv, PubMed Central, Europe PMC, ERIC, SSRN, RePEc | Improve coverage in specialist domains |
| Citation and identity infrastructure | OpenCitations, ORCID, ROR | Trace citations, authors, and institutions |
| Books and libraries | WorldCat, Open Library, Google Books, Internet Archive, HathiTrust | Find editions, chapters, holdings, and lawful access routes |
| Business and policy | World Bank, OECD, IMF, ECB, Eurostat, SEC EDGAR, Companies House | Find official data, reports, filings, and institutional evidence |
| Patents and standards | WIPO PATENTSCOPE, Espacenet, Google Patents, USPTO, NIST, IETF, W3C, ISO | Find technical prior art, specifications, and standards |
| Datasets and research outputs | Zenodo, OSF, Figshare, Dryad, Dataverse | Find data, software, protocols, and supplementary material |
| Regional and language-specific | SID, Magiran, Noormags, IranDoc, ISC, SciELO, Redalyc, AJOL, J-STAGE, CiNii, KCI, CNKI | Reduce English-language and geography bias |

## How to interpret access fields

- public: public search or public metadata is available without a subscription; it does not imply every document is open access.
- freemium: some features or records are free, while quotas, advanced search, exports, or content may be restricted.
- institutional_or_subscription: access may require a university, library, company, or individual subscription.
- mixed: access varies by record, provider, jurisdiction, or feature.
- manual_or_browser: use an authorized interactive interface; do not infer a public API.
- public_api: a documented public API exists, subject to current terms and limits.
- api_key_or_registration: an API key or account is required for at least some programmatic access.
- unknown_or_variable: verify the live terms before using or describing access.

## Source selection rules

1. Start with sources that index the resource type and discipline, not merely the most familiar search engines.
2. Use at least two independent discovery systems for important academic searches where available.
3. Add regional and language-specific databases when geography or language matters.
4. Use official and primary sources for regulations, company filings, standards, economic statistics, and policy claims.
5. Use practitioner reports to understand industry context, not as automatic substitutes for independent research.
6. Search both metadata indexes and full-text repositories. They solve different problems.
7. Treat multiple interfaces over the same underlying corpus as correlated coverage, not fully independent evidence.
8. Record why a source was not queried: unavailable, restricted, irrelevant, redundant, or outside scope.

## How to discover additional directories

Do not stop at the seeded registry. For each important topic, use available web search and specialist sources to discover additional directories. Useful discovery query patterns include:

- subject-specific bibliographic databases for [discipline or topic]
- open access repositories and thesis repositories in [country or language]
- grey literature databases for [sector or policy area]
- research data repository registries for [discipline]
- national library catalogs and university repository networks in [region]
- patent, standards, clinical-trial, grant, and company-record databases for [domain]

Check repository registries such as OpenDOAR, ROAR, and re3data; open-access journal/book directories such as DOAJ and DOAB; and specialist registries such as FAIRsharing where relevant. These are themselves discovery sources that lead to additional repositories and databases.

For every newly found source, verify the official domain, coverage, record types, geographic/language scope, search interface, API or export availability, authentication, rate limits, license, and terms. Add unverified candidates to the working search plan with status candidate; do not silently promote them to a tested integration. Persistent changes to a shared registry should follow the user's repository or project instructions.

## Search-engine and automation boundaries

The agent may use its native search engine(s), browser, research mode, and authorized connectors. If the environment exposes more than one independent search engine, use more than one for exhaustive discovery and record which engines were actually queried.

Do not scrape search-result pages or defeat bot controls. Google Scholar explicitly asks automated software to respect robots.txt and does not provide bulk access. Use it interactively when available and use its cited-by links for manual discovery; use documented APIs and alternative citation services for programmatic work.

## Registry maintenance

When adding a source, record:

- Stable id, name, canonical URL, and category.
- Resource types and geographic/language coverage.
- Access model and required account/API key.
- API documentation URL only when it has been confirmed.
- Automation mode: public API, native search/browser, bulk download, or manual.
- Known limitations, terms, rate limits, and relevant deprecation notices.
- Review status and date.

Before each substantial search, recheck the most important endpoints and provider terms. When an endpoint changes, update the registry and adapter rather than silently falling back to guessed URLs. Do not remove a source solely because it is temporarily unavailable; mark its current status and retry later when useful.

## Seed registry status

The registry is a curated starting set, not a verified census of all directories. Entries marked candidate need a live check before automation. Entries marked primary-docs-checked have an official documentation or service page recorded, but their availability and terms must still be rechecked at use time.


Category values use lowercase kebab-case. `last_verified` is an ISO date (YYYY-MM-DD) only after an actual documented check, otherwise null. Historical primary-docs-checked status means a documentation URL was recorded, not that an endpoint was tested or currently works. Validate the registry locally before distribution.
