# Search methodology

## 1. Concept decomposition

Convert the research question into concept blocks. For example:

| Concept | Synonyms and variants |
|---|---|
| AI | artificial intelligence, machine learning, generative AI, large language model, algorithmic system |
| Work | job, task, occupation, workflow, work design, labor, employment |
| Organization | firm, enterprise, institution, team, organizational context |
| Learning | organizational learning, knowledge sharing, absorptive capacity, capability development |

Use OR within a concept and AND between concepts. Add related concepts only when they represent a plausible alternative term or theoretical neighbor.

## 2. Query families

Prepare a small family of distinct queries rather than one extremely long Boolean string:

- Broad concept query.
- Exact phrase query.
- Construct / theory query.
- Method or population query.
- Author / institution / venue query.
- Counterevidence query.
- Non-English query.
- Grey-literature / official-source query.

Example patterns (adapt syntax per database):

~~~text
("generative AI" OR "large language model*" OR LLM*)
AND
("organizational learning" OR "knowledge sharing" OR "absorptive capacity")

("AI-enabled work" OR "human-AI collaboration")
AND
(productivity OR coordination OR authority OR "work design")

("algorithmic management" OR "AI management")
AND
(worker* OR employee* OR organization*)
AND
(critique OR limitation OR failure OR inequality OR resistance)
~~~

Do not copy these strings unchanged into every platform. Some APIs do not support Boolean syntax or field tags. Confirm each provider's query grammar.

## 3. Search by resource type

| Need | First-line sources | Additional discovery |
|---|---|---|
| Broad scholarly articles | OpenAlex, Semantic Scholar, Google Scholar, Crossref | BASE, CORE, OpenAIRE, Dimensions, Lens |
| Biomedical | PubMed, Europe PMC, PMC | WHO ICTRP, clinical-trial registries, regulator sources |
| Computer science / physics / math | arXiv, Semantic Scholar, OpenAlex | ACM, IEEE, DBLP, institutional repositories |
| Economics / business | RePEc, SSRN, NBER, OpenAlex | IDEAS, EconStor, OECD, World Bank, IMF |
| Education | ERIC, OpenAlex, Google Scholar | national education repositories, theses |
| Books | WorldCat, Open Library, Google Books | DOAB, OAPEN, publisher and university catalogs |
| Theses | institutional repositories, OpenDOAR, CORE | national thesis catalogs and library discovery |
| Policy / official data | issuing institution, regulator, statistical agency | World Bank, OECD, IMF, UN, EU, national portals |
| Patents | Google Patents, Espacenet, WIPO PATENTSCOPE | national patent offices, Lens |
| Standards / technical specifications | issuing standards body, NIST, IETF, W3C | standards catalogs and technical repositories |
| Datasets / software | Zenodo, DataCite, Figshare, OSF | Dryad, Dataverse, institutional repositories |

## 4. Search-engine diversity

Search engines have different indexes and ranking systems. Use more than one independent engine for exhaustive discovery when the current environment permits it. Record engine names and query dates. Do not treat repeated results across multiple interfaces as independent confirmation.

If only one search engine is available, state that constraint and broaden through domain-specific databases, public APIs, institutional repositories, and citation chaining.

## 5. Citation chaining

For a seed article:

- Backward: inspect its reference list and cited foundational works.
- Forward: find newer works that cite the seed.
- Lateral: search similar works, shared keywords, authors, datasets, methods, and venues.
- Version: look for preprint, accepted manuscript, published version, corrections, and translations.
- Counterevidence: search for replications, critiques, null findings, contradictory results, and retractions.

Record which seed caused each new discovery. Do not treat citation count as quality.

## 6. Grey literature and business sources

Search reports, theses, conference abstracts, government records, working papers, standards, technical reports, company filings, and institutional publications when they are relevant to the question.

For consulting and analyst publications, capture sponsor, publisher, methodology transparency, sample, and commercial purpose where available. Distinguish evidence from opinion, market estimates, forecasts, and promotional claims.

## 7. Saturation and stopping

For exploratory work, stop when:
- The agreed scope is covered by the planned source categories.
- New queries mostly return known records.
- Citation-chaining rounds produce few new relevant records.
- The marginal value of more searching is low relative to the user's goal.

For systematic work, define stopping rules in the protocol and document deviations. Do not infer saturation merely because one search engine returns repetitive results.
