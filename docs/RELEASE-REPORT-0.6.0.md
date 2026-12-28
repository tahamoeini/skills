# v0.6.0 candidate verification report

Date: 2026-12-28. Baseline: main commit 85420454e9c9d90bbf750477d6d9570e93e3bf5d0b0c34feeee71a6d7fcc84c3; published baseline v0.5.0. This report records local candidate checks, not a claim of publication. Follow RELEASES.md for remote gates and see GitHub Actions/releases for exact final status.

## Review scope and dispositions

- Retrieved the full pinned tree (377 tracked blobs; verified source blob identities), audited metadata and entry-point structure for all 55 packages, checked supporting-resource references through the collection validator, reviewed applicable Persian, document, presentation, artifact, routing and security constraints, and examined changed text/code. No skill ID removed or renamed.
- Found stale README collection counts/version after v0.5.0 publication, no root agent entry point, lexical-only routing with common missed task phrases, and insufficient cross-format distinctions between Unicode, proofing language, RTL, alignment and font. Corrected those; added a common Persian policy, format matrix, focused helper and explicit acceptance criteria/handoffs.
- Retain beta maturity: independent package contents, validity and designed test cases do not establish flawless practical workflows. See [per-package audit ledger](SKILL-AUDIT-0.6.0.csv). All 55 packages were covered by automated structural and discovery checks; this is not an independent expert review of every domain claim or runtime path.
- Preserve the narrow scope of actual document operations: no blanket replacement, no unapproved upload, no source overwrite. New read-only helper is bounded, rejects DTD/encryption/duplicate members, and emits no content excerpts. PowerPoint VBA is selected-text only; native runtime remains untested.

## Local results

Environment: Linux, Python 3.12.16, PyYAML 6.0.3, lxml 6.1.1 (local installed dependency does not match the pinned 6.2.1; exact pinned environment is a CI gate).

| Check | Result |
|---|---|
| Dependency declaration alignment | PASS |
| Generated catalog check | PASS |
| Collection validator | 55 skill packages; 4 smoke checks PASS |
| Isolated unit suites | 69 tests PASS (six suites), including 6 cross-format audit and 4 discovery tests |
| Python compilation | PASS |
| High-signal secret check | 0 matches; not full-history Gitleaks |
| Bidi controls | 0 findings; Persian ZWNJ/ZWJ retained |
| Archive generation and inspection | 55 ZIPs; CRC, entry points, LICENSE presence and SHA-256 manifest verified |
| git diff --check | PASS |

## Discovery: deterministic, not model activation

55 newly authored task queries (one per package; not an independent held-out benchmark): curated registry alone returned all 55 at rank 1; local registry + SKILL.md lexical search returned 54 at rank 1 and 55 in top 3. Repository-only/connector users can use registry descriptions/aliases/synonyms and pinned relative paths without Python. Search output explicitly provides the entry point.

On 217 existing single-positive designed activation prompts, comparing the unchanged baseline and current local search:

| Method | Top 1 | Top 3 | Top 5 | Top 10 |
|---|---:|---:|---:|---:|
| Baseline metadata only | 68 | 107 | 124 | 150 |
| Candidate metadata + entry-point terms | 102 | 154 | 174 | 193 |

These prompts include contextual/underspecified cases and are not measured model activations. Candidate search was tuned against these known cases; results are not independent generalization evidence. Follow up on misses with semantic task reasoning, catalog/category and related-skill fallback; do not equate a rank with an activation decision.

## Pending remote and native gates

Exact candidate GitHub CI matrix (Ubuntu, Windows, macOS on 3.11/3.12), OverlayFS, dependency audit, SkillSpector, main-commit full-history manual Gitleaks and publication are remote gates, not certified by this local report. Native Office/Google Workspace/LibreOffice rendering, macro execution, inherited format resolution, PDF OCR and external model/host behavior have not been verified. New audit has intentionally limited object coverage, and cannot establish complete language repair or visual acceptance.
