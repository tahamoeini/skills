# Master mission change and migration report

## Added
- Sixteen independently installable skill packages with designed positive, edge and nearby non-trigger evaluation cases.
- Two opt-in Iranian domain profiles in the existing research-discovery and payment-product packages.
- Requirement and decision schemas; common contracts and evidence protocol; Persian-language and Iranian-locale resources; Persian evaluation fixtures; artifact acceptance profiles; private-profile schema and synthetic example.
- A conservative Persian text normalization utility with six synthetic unit tests and a bidi-control scanner with a ZWNJ preservation test.
- English and Persian architecture, routing, security, acceptance and usage documentation.
- Capability traceability and mission validation records.
- A 54-skill audit inventory with package-level structure, activation case counts and retain dispositions.

## Modified
- Six existing skill capabilities: software requirements, AI benchmark selection, AI evaluation troubleshooting, multilingual document QA, presentation architecture and project skill orchestration.
- Two existing specialists: research discovery and fintech payment product specification.
- Skill collection metadata, generated catalog/registry/manifest/checksums and the structured evaluation corpus.
- Contributor, quality, security and CI guidance.
- Standalone package resources, package-local links, and source-level network access metadata.

## Removed, archived or renamed
No package IDs or paths were removed or renamed. No confirmed orphaned file was deleted. Five useful templates/examples are now linked from their owning workflows. The source-map compatibility index and historic evidence remain.

## Dependencies and compatibility
No new runtime dependencies were added. The collection metadata schema remains version 1. Sixteen new package IDs are additive; two Iranian capabilities reuse existing packages through optional profiles. Existing installation and package formats remain unchanged.

## Migration
No migration is required for existing packages. Consumers may install the new packages individually. Consumers who mirror generated registry or checksum artifacts must refresh them from the new collection source. Iranian profiles are opt-in. The Persian normalizer performs only explicit transforms and does not migrate stored data automatically.

## Known boundaries
The normalizer does not establish identity, ownership, account existence or current validity. It does not embed a national-ID checksum, country-specific IBAN length table, calendar conversion library or currency assumption. Those require a verified authoritative source and appropriately reviewed synthetic vectors. External host activation, accessibility across target applications and full CI/history scans require release-stage review.
