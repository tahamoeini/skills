# Catalog governance

This policy applies to package selection, catalog metadata, corrections and retirement in this repository. It records what the collection has reviewed; it does not imply that every skill has been evaluated on every host. See the [four-directory benchmark](REFERENCE-BENCHMARKS.md) for the practices that prompted this policy.

## Admission

A skill is suitable for the catalog when it:

1. Addresses a recurring task with a clear user outcome and a distinct scope.
2. States when it should and should not activate, its inputs, outputs, prerequisites, failure paths and authority limits.
3. Includes only supporting files that materially help the task; required sources, licenses and external dependencies are identifiable.
4. Can be reviewed for privacy and safety. Scripts and network behavior receive source review and bounded checks before they are recommended.
5. Has positive and negative designed cases that name expected behavior. These cases remain hypotheses until actual host observations are recorded.

Popularity, stars, directory placement and novelty do not satisfy these criteria. Admission is a maintainer decision recorded in source changes; it is not an independent certification.

## What catalog signals mean

| Signal | Meaning | Does not establish |
|---|---|---|
| Version and `beta` maturity | Maintainer-declared package revision and lifecycle state. | Cross-host compatibility, quality, safety or production readiness. |
| Last package commit and source revision | Where the package came from and when its tracked path last changed in the pinned checkout. See [package provenance](QUALITY.md#per-package-provenance). | That the change was substantively reviewed, that the package is current for a task, or that it works. |
| Designed evaluation cases | Intended activation boundaries and expected behavior. | Measured model selection, output quality or safety. |
| Reviewed host observation | A specific host/model/package revision produced the recorded activation or output result. | Results on other hosts, versions, prompts or tasks. |
| Category, tags and relationships | Editorial routing metadata maintained to help discovery. | A quality rank or measured relevance. |

The generated registry currently leaves `last_evaluated` and `eval_score` null. Change those fields only through a reviewed metadata update backed by an observation record. Report a blocked or unmeasured host run as such. Never convert a designed prompt, package listing, or static check into a quality score.

## Corrections and review

Report a suspected error with the [catalog correction issue form](../.github/ISSUE_TEMPLATE/catalog_correction.yml), including the affected skill/page, exact claim, supporting evidence and proposed fix. Submit a focused pull request when you can make the correction directly. The maintainer should review the evidence, update the package and generated catalog where appropriate, and record a user-visible reason when a material claim changes. If evidence cannot settle a claim, label it unknown or disputed instead of silently promoting it to verified.

For a credible security, privacy, rights or safety issue, prioritize containment. Use the private reporting route in [SECURITY.md](../SECURITY.md) for vulnerability details, credentials or sensitive evidence. Mark an affected package as under review or remove it from active routing until the concern is resolved; keep enough public change history to explain the action without exposing sensitive details.

## Retirement and replacement

Retire a package when it is unsafe to keep recommending, its source rights cannot be established, its upstream dependency disappears and the workflow no longer works, or a supported replacement fully supersedes it. A stale commit alone is a review signal, not an automatic removal rule.

For a renamed or superseded skill, follow the [stable-ID and deprecation policy](DEPRECATION.md): state the reason, replacement, migration path and intended removal release. Remove retired packages from `skills/collection.json`, regenerate the catalog and checksums, and mention the change in release notes. Do not leave a dead catalog entry or silently redirect users to a materially different workflow.

## Editorial and commercial disclosure

Categories, routing terms and inclusion decisions are editorial. This repository does not rank packages by stars or sell catalog placement. If a paid, affiliate, sponsorship or other material relationship is introduced, disclose it next to the affected recommendation and in the relevant repository policy before it can influence presentation. Do not let payment change admission or routing order.
