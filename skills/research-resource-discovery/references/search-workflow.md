# Detailed search workflow

Consult this guide for broad discovery, domain-specific search design, and ambiguous records. Supporting paths mentioned below are relative to the skill folder.

## Workflow

### 1. Translate the request into a search model

- Break the topic into core concepts, constructs, synonyms, spelling variants, abbreviations, historical terms, competing terminology, and adjacent concepts.
- Generate controlled vocabulary where applicable (for example MeSH, Emtree, ERIC Thesaurus, subject headings, IPC/CPC patent classes).
- Generate English and requested-language equivalents. Search important terms in their original language; do not rely only on machine-translated English.
- Separate broad discovery queries from precise phrase and identifier queries.
- Create inclusion and exclusion rules before screening when the task requires systematic or high-recall searching.

### 2. Build a source plan

Consult the source-registry.json and source-registry-guide.md references as a starting point, not a closed list. Actively look for relevant directories missing from the registry, especially subject-specific indexes, repository registries, national catalogs, grey-literature collections, and regional-language databases. Search for the directory itself, inspect its official scope and access terms, and record it as a candidate before relying on it.

Select sources based on the topic and resource type:

- General scholarly indexes for cross-disciplinary discovery.
- Subject databases for discipline-specific coverage.
- Preprint servers and working-paper repositories for emerging or unpublished research.
- Institutional repositories and open-access aggregators for accessible copies.
- Citation indexes and bibliographic APIs for reference expansion.
- Book catalogs and open-book repositories for monographs and chapters.
- Official institutions, regulators, standards bodies, company registries, and statistical portals for primary records.
- Patent databases, dataset repositories, software archives, and technical documentation where relevant.
- Regional and language-specific indexes for local coverage.
- Business and consulting publishers as practitioner context, with their commercial and methodological limitations clearly stated.

Do not select sources merely to increase the source count. Record why a source is relevant.

### 3. Inspect available tools and access

Before searching, identify the tools actually available in the current agent environment:

- Native web search engines and research modes.
- Browser navigation and page retrieval.
- Installed academic, citation, library, data, or repository connectors.
- API execution, code execution, and network access.
- User-connected sources, only when clearly relevant and authorized.

Use the most direct permitted method. Prefer documented public APIs for repeatable metadata retrieval; use native search/browser tools for web discovery and services without usable public APIs. Do not assume that a website listed in the registry is connected or queryable.

If Python and network access are available, the optional scripts/federated_search.py can query its supported public APIs. Read references/api-integration.md first. Confirm the query and selected destinations before using the required --allow-network switch. The script is an optional adapter, not a requirement for using the skill.

### 4. Generate and distribute queries

Create a query matrix with:

- Concept combinations and Boolean variants.
- Exact phrases and title-only searches.
- Author, institution, journal, publisher, DOI, ISBN, patent, grant, and organization identifiers when known.
- Synonyms, acronyms, spelling variants, transliterations, and local-language phrases.
- Date and document-type filters only when justified.
- Queries designed to find disagreement, limitations, null results, replications, critiques, and review papers.

Translate syntax per database. Do not assume that Boolean operators, wildcards, proximity operators, field tags, stemming, or phrase matching behave identically across engines.

For broad discovery, search independent indexes rather than repeatedly querying the same underlying corpus through different interfaces. Record overlap and likely indexing dependencies.

### 5. Search in layers

Run the following layers as appropriate:

1. Broad web and scholarly discovery.
2. General academic indexes and bibliographic APIs.
3. Subject-specific databases and specialist repositories.
4. Preprint, working-paper, thesis, conference, and grey-literature sources.
5. Books, chapters, reports, standards, patents, datasets, and official records.
6. Regional and non-English sources.
7. Company, market, industry, and practitioner sources.
8. Reference-list checking and forward citation searching.
9. Author, research-group, institutional, funder, project, and venue searches.
10. Targeted searches for counterevidence, corrections, retractions, and later versions.

Use the platform's native search/browsing capability where appropriate. If Google Scholar is used, access it through permitted interactive/native search only; do not scrape it or attempt bulk extraction. Respect its robots.txt and its stated lack of bulk access. Use other indexes and citation services for programmatic expansion.

### 6. Expand recursively, with stopping rules

For each high-value seed record:

- Inspect its reference list (backward chaining).
- Find works that cite it (forward chaining).
- Search its title, DOI, author names, and key phrases.
- Find related works, review papers, replications, critiques, and newer versions.
- Identify prolific or central authors and relevant research groups.
- Follow relevant datasets, software, grants, standards, patents, and policy documents.

Use bounded rounds (normally two or three for an exploratory search; more when the user requests systematic depth). Continue while new rounds yield materially relevant records. Stop or narrow when marginal yield becomes low, sources repeat, or the agreed scope is met. Record the stopping rule and any unsearched branches.

### 7. Normalize and deduplicate

Normalize metadata without destroying the original record:

- DOI: remove resolver prefixes and normalize case/whitespace.
- ISBN: retain edition and format distinctions.
- Titles: normalize Unicode, punctuation, and whitespace for matching only.
- Authors: preserve original spelling and order; use ORCID where available.
- Dates: retain exact available date and separately derive year.
- Versions: distinguish preprint, accepted manuscript, version of record, repository copy, translation, and edition.

Merge only records with strong identity evidence (same DOI or an equivalently strong identifier). Treat title/author/year similarity as a duplicate candidate, not automatic proof. Different DOIs, editions, translations, or publication versions may be related works rather than duplicates.

Use scripts/deduplicate_records.py on JSON exported by the federated search script when helpful. Review possible-version groups manually.

### 8. Verify bibliographic identity and publication status

For every source used as evidence, verify the record against the best available authority:

- Publisher or journal landing page for the version of record.
- DOI registry (Crossref or DataCite) for DOI metadata.
- Official repository record for repository-hosted material.
- Official institution, regulator, standards body, court, statistical agency, or company filing for primary records.
- Library catalog or publisher record for books and editions.
- Author ORCID or institutional profile as supporting identity evidence, not sole proof of a publication.

Check title, authors, year/date, venue/publisher, volume/issue/pages or article number, DOI/ISBN, document type, and version. A resolving DOI can still identify the wrong item; compare metadata.

Classify publication status explicitly:
- Peer-reviewed publication — only when the venue/item's review status is supported by a reliable record.
- Preprint / working paper — not yet established as peer reviewed.
- Accepted manuscript / author manuscript.
- Conference paper / proceedings.
- Thesis / dissertation.
- Book / book chapter.
- Technical, institutional, regulatory, consulting, or industry report.
- Dataset / software / patent / standard / legal or administrative record.
- Commentary / news / blog / promotional material.

Do not infer peer review from a journal-like title, indexing, a DOI, or an abstract.

### 9. Verify access and rights

Classify access separately from publication status:

- Full text accessible from publisher.
- Legitimate repository copy accessible.
- Open-access status reported by a trusted metadata source.
- Free-to-read copy; license or reuse rights not established.
- Abstract/metadata only.
- Paywalled or restricted.
- Embargoed.
- Access status unknown.

Prefer publisher open access, institutional repositories, subject repositories, author-accepted manuscripts, and other legitimate copies. Use DOI-level open-access resolvers when appropriate. Do not assume that a freely downloadable PDF is licensed for redistribution. Record license and version when available.

Important current caveat: Unpaywall's general search endpoint was retired on 18 September 2026; use its DOI lookup only, or use OpenAlex for current broad discovery and open-access location metadata. Recheck service documentation before depending on an endpoint.

### 10. Assess relevance and evidence quality

Do not collapse source authority, topical relevance, and methodological quality into one opaque score.

For each important record, assess separately:

- Relevance to the research question.
- Source authority and publication status.
- Research design and methodological fit.
- Sample, setting, data, measures, and analysis (when available).
- Recency and whether it is foundational.
- Transparency, reproducibility, conflicts of interest, and funding.
- Limitations, external validity, and potential bias.
- Whether the full text or only the abstract was inspected.
- Corroboration and disagreement across independent sources.

Citation counts, journal metrics, search ranking, and AI-generated relevance scores are discovery signals only. They are not direct measures of truth or methodological quality.

### 11. Maintain a coverage and provenance ledger

For each source or search run, record:

- Source name, URL, source category, and access route.
- Search date/time in UTC.
- Exact query or a reproducible query identifier.
- Tool/API and version if known.
- Search mode, filters, language, date limits, and result limit.
- Results retrieved and duplicates removed.
- Status: queried, not queried, unavailable, restricted, failed, or deferred.
- Reason for failure or exclusion.
- Any rate-limit, authentication, coverage, or pagination constraints.

Never represent a failed source as searched successfully. Do not count unqueried or inaccessible sources as zero-result sources.

### 12. Produce a useful research package

Choose deliverables appropriate to the task. Prefer a concise result plus a complete machine-readable or reproducible appendix when breadth matters.

Possible outputs:

- Search strategy and scope assumptions.
- Source coverage table.
- Annotated bibliography.
- Evidence matrix.
- Candidate / verified / unresolved reference list.
- Full-text access and version report.
- Citation-chain map or author/institution map.
- Counterevidence and research-gap list.
- Search log and screening ledger.
- JSON, CSV, RIS, BibTeX, or Markdown export when supported.

Every substantive claim in the narrative must link to the source that supports it. Keep citations close to claims. Distinguish findings read in full text from abstract-only or metadata-only records.
