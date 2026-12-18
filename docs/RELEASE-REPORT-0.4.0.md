# v0.4.0 release verification

**Release type:** beta collection release  
**Verification date:** 2026-12-18  
**Cross-platform code commit:** [`777bfcdd1dac9fd0d41ccc376fa9bf8b115315f26997db87a50eebd6f89c06cf`](https://github.com/tahamoeini/skills/commit/777bfcdd1dac9fd0d41ccc376fa9bf8b115315f26997db87a50eebd6f89c06cf)  
**Full-history scan commit:** [`320d6fde29dd7baf951eabab86b5aa68dd219db5c5e73476fc53d964b20b5c4b`](https://github.com/tahamoeini/skills/commit/320d6fde29dd7baf951eabab86b5aa68dd219db5c5e73476fc53d964b20b5c4b)  
**Scope:** repository tooling, generated catalog and packages; no host/model activation study

## Local checks

The release candidate was checked in the workspace with Python 3.12.16. All checks passed:

| Check | Result |
|---|---|
| `python scripts/build_catalog.py --check` | Pass; generated files match the curated collection source |
| `python scripts/check_dependencies.py` | Pass; collection and standalone dependency constraints align |
| `python scripts/validate_collection.py --run-tests --format json` | Pass; 38 packages and 4 helper smoke checks |
| `python scripts/run_unit_tests.py` | Pass; 31 tests across four suites |
| `python -m compileall -q scripts skills tests` | Pass |
| `python scripts/check_secrets.py` | No high-signal matches; this local scanner is not comprehensive |
| `python scripts/package_skills.py --output <fresh-directory>` | Pass; all 38 ZIPs passed CRC and SHA-256 manifest checks and included the collection license |

The regression suite covers both previously published fixes, including misleading device metadata in staged moves and discovery tag scoring. It also checks installer rollback and symlink boundaries, multi-skill evaluation scoring, dependency alignment, platform-sensitive checksum handling, and new skill utilities.

## Remote CI and security scans

[GitHub Actions run #4, attempt 2](https://github.com/tahamoeini/skills/actions/runs/50350724685) passed the code changes on commit `351cdf2`. The later [run #5](https://github.com/tahamoeini/skills/actions/runs/50356571377) passed on the reviewed release-candidate commit `777bfcdd`:

| Job | Result |
|---|---|
| Ubuntu, Python 3.11 and 3.12 | Pass |
| Windows, Python 3.11 and 3.12 | Pass |
| macOS 15, Python 3.11 and 3.12 | Pass; the first Python 3.11 attempt was canceled before execution and the isolated rerun passed |
| Linux OverlayFS regression suite | Pass |
| Gitleaks and `pip-audit` security job | Pass for the pushed commit range and declared requirements |

A full-history `workflow_dispatch` on commit `777bfcdd` found three `generic-api-key` false positives: a benign phrase in historical review documentation and two generated SHA-256 digests in `skills/CHECKSUMS.json`. Manual review confirmed they are not credentials. The root [`.gitleaksignore`](../.gitleaksignore) contains only those three exact fingerprints; it has no path-wide or rule-wide suppression.

The subsequent [run #8 security job](https://github.com/tahamoeini/skills/actions/runs/50359240816/job/155356673580) on commit `320d6fde` passed Gitleaks across the full Git history and passed `pip-audit` for the root and two skill-level requirements files declared in the workflow. The full cross-platform matrix for the release code had already passed in run #5; the only repository change between the tested code commit and scan commit was the exact-fingerprint Gitleaks allowlist.

## Evaluation limits

All 38 packages remain beta. The repository has designed activation cases, but no new runs were made on external agent hosts or models during this maintenance. The catalog therefore does not claim measured activation rates, output quality, safety effectiveness or universal host compatibility. Local code and metadata checks establish repository consistency only.
