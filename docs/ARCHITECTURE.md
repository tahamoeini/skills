# Architecture and integration

## Design
The collection is a set of independently installable Agent Skills. Catalog relationships guide routing; they are not runtime imports. Keep each package useful on its own and load detailed references only when needed. Shared repository resources define consistent concepts, while standalone skill instructions repeat only the minimum needed for safe operation.

## Layers
1. **Governance:** evidence, requirement lifecycle, privacy, security, acceptance and handoff conventions.
2. **General capabilities:** requirements, model evaluation, acquisition, document QA, presentations and artifact acceptance.
3. **Language capabilities:** Persian editing, localization, OCR/recovery, academic writing, translation and speech processing.
4. **Regional capabilities:** Iranian data formatting, regulatory and administrative research, correspondence and market research.
5. **Specialists and shared resources:** the existing payment and research-discovery packages hold opt-in Iranian profiles; shared schemas, templates, validation profiles and evaluation fixtures reduce duplication.
6. **Tooling:** catalog generation, package validation, local utilities and CI. Utilities are deterministic and optional; no runtime service is required.

## Consolidated capabilities
- Iranian research discovery is a dated source profile in research-resource-discovery; it uses the existing deduplication, provenance and source-quality workflow.
- Iranian payments domain is an opt-in profile in fintech-payments-product-specifier; it adds local source discipline and terminology without inventing private APIs or duplicating transaction lifecycle requirements.
- Persian document engineering is covered by the upgraded multilingual-document-formatter-qa plus the existing Persian DOCX specialist.

## Handoffs
Choose the minimum sufficient set. For a Persian academic document, combine research/methodology review only when needed, Persian academic writing, language editing, formatting and final acceptance. For Iranian fintech, start with the payment specialist and add regulatory research or data normalization only when that evidence is relevant. For long-running work, add state/handoff management and evidence tracking.

## Language and region
Persian support is independent of Iranian locale support. Select language variety and script for the user; apply Iranian calendar, currency, telephone, institution or regulatory conventions only when the task requests that region. Keep Dari and Tajik handling distinct where relevant.

## Release and maturity
Every package remains beta until external host activation, output quality and safety are measured. Designed cases validate intent and boundaries, not model behavior. See [QUALITY.md](QUALITY.md) for the repository's evergreen quality gates and [RELEASE-REPORT-0.6.0.md](RELEASE-REPORT-0.6.0.md) for the latest scoped validation evidence.
