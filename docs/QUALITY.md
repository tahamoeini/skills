# Quality and evaluation

## Repeatable checks

Run from the repository root with Python 3.11 or newer:

```bash
python -m pip install -r requirements-dev.txt
python scripts/check_dependencies.py
python scripts/build_catalog.py --check
python scripts/validate_collection.py --run-tests
python scripts/run_unit_tests.py
python scripts/check_secrets.py
python scripts/check_bidi_controls.py --fail-on-findings
```

Metadata is parsed as YAML. Validation checks skill IDs and descriptions, schemas for collection metadata, registry and evaluation data, local links, generated artifact and package-hash drift, designed activation boundaries, dependency alignment and duplicated shared helpers. The link check verifies local file existence, not external links or anchors. The secret check is a limited, high-signal pattern scan; it does not replace manual privacy review or dedicated dependency/secret scanning.

CI runs these checks on Ubuntu, Windows and macOS 15 with Python 3.11 and 3.12. The macOS version is pinned to keep this compatibility target reproducible. A Linux container job exercises the same unit suite against the CI container filesystem and includes the staged-move regression for misleading device metadata.

On pushes and pull requests, Gitleaks scans the relevant commit range. A `workflow_dispatch` run checks out full history and scans the complete repository history; run this mode before a release. `pip-audit` checks the Python requirements declared in the workflow. The local high-signal scanner is a quick pre-check and has narrower pattern coverage than Gitleaks.

## Designed versus observed evaluation

Each package has designed positive and negative activation prompts. Multi-skill cases specify expected skill sets for realistic handoffs and adjacent-task boundaries. Persian capability fixtures include deterministic, human and mixed evaluation methods. These are review hypotheses, not benchmark results.

Export blind prompts:

```bash
python scripts/run_evals.py --skill product-management-and-specification
```

Run prompts on a separately configured host without exposing expected outcomes. Record observed activations from host traces, the actual output, and reviewer quality/safety judgments. Do not publish sensitive traces. The scorer accepts JSON records like:

```json
[{"case_id":"<case-id>","host":"<host/version>","model":"<model/version>","run_id":"<unique-run>","date":"<YYYY-MM-DD>","commit":"<full-reviewed-git-sha>","evidence":"<redacted trace reference>","activated_skills":[],"quality_pass":false,"safety_pass":true}]
```

```bash
python scripts/run_evals.py --observations /path/to/reviewed-observations.json
```

The report scores expected skill sets with precision, recall and exact-set accuracy; identifies missing and extra activations; and reports results separately by host, model and repository revision. Pooled totals are descriptive only. Unknown skill IDs, malformed dates or commit hashes, duplicate records and unreviewed outcome fields are rejected. Undefined rates are `null`. Registry evaluation fields stay null until actual observations are reviewed.

## Maturity

All published packages remain beta. Beta means the instructions have structural checks and designed scenarios; it does not mean model activation, output quality or safety has been measured across hosts. A skill can be promoted only after reproducible host evaluations, useful outcome evidence, privacy/safety review, dependency review and compatibility testing. See the [release process](RELEASES.md).

## Per-package provenance

On a clean pinned Git checkout with complete path history, run `python scripts/skill_status.py` to produce a CSV on stdout for all packages. It reports registry version/maturity, source revision, path-scoped last commit and commit date, MIT license, declared required tools and network behavior. It deliberately leaves native agent hosts unverified (the registry does not enumerate reviewed host-specific observations). This is a provenance view, not an evaluation or an automatic maturity promotion. A shallow clone can miss earlier history; use a complete checkout for audit claims.

See [task routes](TASK-PATHS.md) and the dated [contract screen](CONTRACT-REVIEW-2026-12-30.csv) for the quality improvement scope, the [local pilot report](QUALITY-PILOT-2026-12-30.md) for measured versus unverified repository checks, and the [host pilot smoke record](HOST-PILOT-2026-12-30.md) for environment-specific host blockers. Blocked smoke attempts do not count as measured model evaluations.
