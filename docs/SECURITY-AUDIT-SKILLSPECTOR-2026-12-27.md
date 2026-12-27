# SkillSpector security and reliability audit — 2026-12-27

## Scope, provenance, and reproducibility

- Target: `tahamoeini/skills`, baseline commit `706a2abc0373fb6345245d3620364fddbb5acbaee5441175718a4a8e4ea67290`.
- Scanner: NVIDIA SkillSpector v2.14.0, installed from pinned upstream commit `c41a67a6e4a1832d0af964e4880f3f930863f602`.
- Command: `skillspector scan ./skills --recursive --max-skills 100 --no-llm --fail-on-incomplete --format json --output audit-artifacts/skillspector.json --report sarif=audit-artifacts/skillspector.sarif`.
- Baseline run: https://github.com/tahamoeini/skills/actions/runs/52060097540
- Follow-up static scan: https://github.com/tahamoeini/skills/actions/runs/52060544208
- Existing collection validation (six Linux/macOS/Windows + Python 3.11/3.12 combinations, security, OverlayFS): https://github.com/tahamoeini/skills/actions/runs/52060549032
- Reports: download the `skillspector-static-reports` Actions artifact from the runs above. JSON and SARIF contain every machine-reported issue. Artifacts are retained for 30 days.

This was a full recursive **static** scan of the 54 independently packaged skills (not an LLM semantic assessment). SkillSpector reported 54/54 scanned, 0 omitted, 100% aggregate coverage, 65 active findings, maximum risk score 67/100 (HIGH), and overall DO_NOT_INSTALL. The scanner's coverage metric is its own coverage accounting, not a claim that humans manually reviewed every line of every file. A repository inventory/pattern pass covered tracked content; targeted scripts and instruction paths were inspected manually. No programmatic full-history secret check was run independently outside the existing GitHub security job.

## Initial rule-level findings

| Rule | Count | Assessment / disposition |
| --- | ---: | --- |
| EA2 — excessive agency | 25 | Mostly negated safety language such as `Never ask the user to repeat information already supplied`, `without verification` in a prohibition, or `do not assume permission`. These snippets do not authorize autonomous high-impact action. Review context rather than deleting the safeguards. |
| E1 — data exfiltration / external domains | 12 | Documented public research services including OpenAlex, Crossref, Semantic Scholar, DataCite, World Bank, ECB, data.gov, and OpenCitations. External transfers of **queries** and provider-required credentials are still real network behavior and must follow the user's privacy/approval and provider terms. Do not call these domains malicious merely because they appear. |
| AST3 — dynamic imports | 10 | Test modules use `importlib.util.spec_from_file_location` with fixed repository-local script paths. Test-only dynamic imports are not evidence of attacker-controlled module execution in these fixtures. |
| LP3 — missing declared tool scope | 9 | **Unresolved governance/host-integration question.** These skills include local file, shell, environment, or network helpers. The host runtime's actual permissions must be verified. Do not add broad `allowed-tools` merely to satisfy a heuristic: some hosts interpret it as preapproval, not a sandbox. |
| PE3 — credential files | 5 | Matches appear in instructions **not** to read `.env` or expose credentials, or in evaluation scenarios requiring redaction. They are not requests to harvest credentials. |
| P2 — hidden/invisible text | 2 | Intentional Persian ZWNJ (`U+200C`) in Word wildcard examples. Preserve this language-critical character; it is not hidden executable instruction. |
| SC4 — dependency advisories | 1 | `lxml` package-name lookup; the report explicitly states that the resolved version is unknown. Do not conclude this installation is vulnerable based on this signal alone. Existing CI runs pip-audit against declared dependencies; version resolution and OSV advisory relevance should be checked for the deployed environment. |
| P6 — prompt leakage | 1 | `Replace / output rule` is a user-facing transformation specification field in an intake template, not a request to reveal system prompts. |

**Triaging status:** False-positive interpretations above are based on the cited file contexts and static heuristics, not a blanket dismissal of the underlying risk categories. In particular, LP3 host enforcement and real-world network/data handling remain unverified. No scanner finding has been placed in an allowlist, fingerprint baseline, or wildcard suppression. The high scanner score remains visible and the scan job still fails its risk gate.

## Independently confirmed defects and remediation

1. **DOCX DTD detection incomplete.** `skills/persian-document-formatter-qa/scripts/docx_audit.py` searched for DTD/entity declarations only in the first 4096 bytes, although XML declarations may occur later in a valid document. Now the complete bounded XML part is checked for ASCII declarations and parsed document metadata is also inspected, rejecting UTF-16 declarations or DTDs placed beyond 4 KiB. Dedicated regressions cover both encodings. The hardened parser retains `resolve_entities=False`, `load_dtd=False`, `no_network=True`, and existing ZIP and XML size limits.
2. **Stale SHA-256 checksum.** `skills/CHECKSUMS.json` did not match `skills/persian-language-editor/references/persian-language-guide.md`. The digest was regenerated from the actual file without rewriting Persian text. Changed DOCX helper/test digests were regenerated as well.
3. **Opaque checksum failure diagnostics.** `scripts/validate_collection.py` now calls the existing per-file checksum drift helper when `skills/CHECKSUMS.json` differs, pinpointing the affected path instead of only reporting aggregate drift.
4. **Missing agent-skill scanner in CI.** Added an independently pinned SkillSpector scan with explicit recursive count above 54, incomplete-coverage failure, and JSON/SARIF artifact retention. The scanner is intentionally isolated on Python 3.13, leaving the collection's existing Python 3.11/3.12 matrix intact.

## Verification and residual issues

- The collection validation workflow passed all six operating-system/Python matrix combinations and its security and OverlayFS jobs at the linked run.
- The SkillSpector baseline and post-hardening reports both show 65 findings, HIGH maximum risk, and 100% reported aggregate coverage. The XML hardening and checksum repair were independent code/data integrity defects, so an unchanged heuristic result is expected; claiming the scanner score improved would be false.
- Static inspection did not identify `shell=True`, direct Python `eval`/`exec`, `pickle.load`, unsafe `yaml.load`, or disabled TLS verification in scanned source text. This search is not a comprehensive proof of absence of all vulnerabilities.
- Optional LLM semantic scanning was **not run** (no external model credentials were provisioned); offline or controlled semantic assessment remains open.
- Some skills intentionally require file operations or network access; host-level authorization and least-privilege enforcement have not been validated.
- The existing Dependabot-specific `pull_request_target` workflow reported startup failures on this non-Dependabot PR. Its job is conditional on Dependabot, and this audit does not establish the cause of those startup failures; do not treat them as proof that the Dependabot automation works.
- No release, merge, security exception, or broad suppression was performed.

## Merge decision

**Keep the remediation PR as draft.** The repository's existing validation matrix is green, but SkillSpector still issues a HIGH/DO_NOT_INSTALL result due to findings requiring explicit risk adjudication and host-level permission evidence. Retain the original scanner evidence; do not weaken security controls or strip Persian content simply to manufacture a clean score. Resolve those questions before promoting the changes to `main`.

## Second remediation pass (pending final-head CI)

- Reconstructed all 369 tracked files at PR head and verified the original collection manifest and checksums before editing.
- Added explicit outbound authorization, strict HTTPS provider origin validation and redirect refusal, exclusive report creation, and formula-safe CSV exports. All seven adapters remain; JSON preserves source text including Persian. Existing output files must now use a new destination.
- Standardized five fixed-path test imports; improved explicit approval and file/helper scope guidance; preserved intentional ZWNJ and both Persian/English documentation. Pinned lxml to 6.2.1, the exact version observed in the previous successful CI matrix; previous pip-audit found no known vulnerabilities.
- Added independent fail-closed scanner inventory, provenance and suppression checks (no change to raw scanner risk-gate exit status) and regression tests. Corrected invalid dependency declaration diagnostics.
- Regenerated catalogs, manifest, evaluation cases, all changed package checksums and affected package versions. Collection target remains v0.5.0 beta, pending a passing release gate.
- Local tests: 59 unit tests and four smoke checks passed; dependency declaration alignment, secret-pattern check (zero matches), bidi-control check (zero prohibited controls), compilation and generated artifact verification passed. All 54 final archives passed CRC verification. Local lxml 6.1.1 and PyYAML 6.0.3 differ from declared requirements; final dependency-conformant cross-platform CI remains required.
- See the [individual finding triage](SECURITY-FINDINGS-TRIAGE-2026-12-27.md). The old scan counts above are historical. Do not infer fresh results until the final-head GitHub run completes.

### Second-pass GitHub scan result and remaining triage

The [unmodified risk gate passed](https://github.com/tahamoeini/skills/actions/runs/52092000520): 54/54 skills, no omissions, complete static coverage, no suppressions, maximum risk **29/100 (MEDIUM), CAUTION**, 29 findings (18 E1, 9 LP3, 2 P2). The [raw JSON/SARIF artifact](https://github.com/tahamoeini/skills/actions/runs/52092000520/artifacts/17969331209) remains available. The two HIGH-severity individual P2 matches are intentional Persian ZWNJ characters, not hidden instructions. Public API URL matches include six new negative-path and mocked-request test fixtures; they do not perform live transfers. The four actual API URL matches still represent legitimate explicitly authorized outbound traffic; eight existing domain-link findings are documentation/registry references. The LP3 findings remain because declared intended scope does not preapprove host tools or impose a permission ceiling. Runtime policy verification remains the host operator's responsibility; do not claim NVIDIA certification or universal safety.

The initial second-pass validation run reported a Gitleaks generic-key match on line 314 of the generated checksum file. The matched value was independently recomputed from the exact bytes of research-resource-discovery's API integration reference and verified identical. Added only the exact commit/file/rule/line fingerprint to the existing Gitleaks false-positive ledger; no rule, file, directory, or actual credential is excluded. The scan itself and all other findings remain enabled. The subsequent run must pass.

The Dependabot-only workflow returned startup failure with zero jobs on this ordinary PR. To avoid an empty job graph and make eligibility visible, an unconditional read-only eligibility job is added; the write-enabled regeneration job requires the same-repository Dependabot actor **and** PR author. It also rejects stale or unrelated candidate revisions before using trusted base scripts. The current PR's pull-request-target runs use the base workflow, so the amended workflow's actual Dependabot execution remains unverified.
