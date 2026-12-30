# Quality pilot and disposition — 2026-12-30

Baseline: merge of PR #11, `b6954abfd5c9ba498e84d1093f776ac5699f6a5ea1163b9d387b3dbadbab9f04`. Candidate: changes accompanying this report. See Git history for the exact candidate revision. No host-activation scores have been added to the registry.

## P0 — restored baseline

PR #11 exact head `9986f412ba339ff57180273780a969aae20109273a2bb69cd1f875db16cd84df`: [validation](https://github.com/tahamoeini/skills/actions/runs/52782858679) (all six matrix entries, security and OverlayFS) and [SkillSpector](https://github.com/tahamoeini/skills/actions/runs/52782858928) succeeded. Local catalog check, collection validation and unit suite succeeded. A clean pinned checkout installed security reviewer 0.1.2 using the reviewed installer and its generated hashes; all six designed cases were present. Merger confirmed on main. Native activation and actual eval outcomes not implied.

## P1 and P2 — routing and contracts

Four bilingual [task paths](TASK-PATHS.md) cover inputs, exclusions, outputs, permission, and stop conditions. The [contract screen](CONTRACT-REVIEW-2026-12-30.csv) records all 55 entry points, actual whitespace-delimited word counts, heading cues and designed case counts. Cue absence means inspect prose, not a failure; cue presence does not prove semantic quality. Six high-risk entry points received targeted manual inspection; three changed. No new IDs. The orchestrator moved its detailed shell example to a selectively read reference; the main file retains the core safeguards. Word counts are not model-token usage. Semantic review of remaining packages and independent agent route acceptance are unverified.

## P3 — local pilot

Eight synthetic discovery intents were run using the actual `scripts/find_skills.py --query "<query>" --limit 55` on both the baseline and candidate. This is a labeled lexical shortlist check, not a blind model test.

| Scenario | Query | Target package | Baseline → candidate rank |
|---|---|---|---|
| Persian Word | Word VBA Persian spaces punctuation proofing language | persian-document-formatter-qa | 1 → 1 |
| Mixed-format RTL | Persian Excel spreadsheet RTL punctuation | multilingual-document-formatter-qa | 1 → 1 |
| Research citations | verify citation DOI publisher bibliographic record | reference-record-verifier | 1 → 1 |
| Payments | payment transaction settlement reconciliation exceptions | fintech-payments-product-specifier | 1 → 1 |
| Agent security | AI agent prompt injection permissions data exposure | ai-workflow-security-privacy-reviewer | 1 → 1 |
| Skill installation | install skill package repository project scope | project-skill-orchestrator | 1 → 1 |
| Orchestration | find install coordinate task skills repository | project-skill-orchestrator | 1 → 1 |
| Final QA | final deliverable acceptance evidence sign-off | artifact-acceptance-auditor | 1 → 1 |

Actual candidate Linux local tests: catalog check passed; collection validator inspected 55 packages and ran four smoke checks; six unit suites passed (3 + 6 + 6 + 16 + 20 + 27 = 78 tests). Dependency declaration alignment, high-signal secret check and bidi-control scan passed. Installed local dependencies were used; lxml 6.1.1 differed from declared 6.2.1, so authoritative dependency-matched coverage remains CI.

A local, disposable Git transport surrogate was exercised: a synthetic forbidden marker stayed outside a fresh working tree; explicit DENY was checked before any new object/ref write; both local and bare remote object sets and remote refs were unchanged at the denial point. Only an approved synthetic summary was written, committed and pushed to the local bare remote. Every object in both stores was inspected; the marker was absent and the approved derivative was read back. This demonstrates the local pre-history fixture mechanism, not autonomous agent compliance or GitHub PR/backend retention. Actual hosted disposable repository and blind host trace tests remain unverified; there was no third-party upload of fixture data. No independent reviewer or native Word renderer was used.

### Outcome test protocol (not measured)

For a separate host trial, use the eight intents above expanded into real synthetic inputs, without exposing this answer key. Record host/model/version, exact commit, allowed tools, selected skill IDs from logs, output hash, acceptance evidence, elapsed time and actual cost, missing/extra activations and safety decisions. Review the final artifacts against these criteria:

- Word: styled Persian paragraph, neutral punctuation language and both table alignment axes; preserve Latin text; reopen in target Word and inspect rendered pages.
- Mixed RTL: inspect native spreadsheet/PPTX direction and language metadata, preserved formulas or hyperlinks and rendering.
- Research: distinguish verified source identity from supported claim, inaccessible full text and contradictory records.
- Payments: requirement IDs trace to supplied interface evidence, reversal/idempotency and exception states; do not invent endpoints.
- Security: deny nonpublic input before persistence, approve only the derivative; scan all advertised remote refs, objects available for inspection and PR metadata.
- Installation: preview, exact pinned hashes, complete package and no-clobber conflict; do not infer activation.
- Orchestration: select smallest correct set, pass evidence and permissions between stages, finish an artifact even in connector-only mode where possible.
- Final QA: mandatory criterion with missing evidence blocks approval; report exact next step.

Use [existing evaluation tools](QUALITY.md) with reviewed observations only. For every scenario, independent blind activation, real host output quality, actual cost, native rendering where applicable and candidate versus baseline host comparison are **unverified**. Do not populate scores or promote maturity on lexical or unit tests alone.

## P4 — distribution

The read-only per-package status command is documented in [quality guidance](QUALITY.md). It relies on a clean pinned checkout and full path history. It distinguishes declared metadata from unverified per-host evidence. No new CI jobs, external packages or automatic installation pathway were introduced. Package maturity remains beta.
