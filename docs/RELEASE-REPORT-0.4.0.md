# v0.4.0 release verification

**Release type:** beta collection release  
**Verification date:** 2026-12-18  
**Tested code commit:** [`351cdf255b04be4ca619fb2fd79a98358c99777bc5a4363e877b508f612eb4e1`](https://github.com/tahamoeini/skills/commit/351cdf255b04be4ca619fb2fd79a98358c99777bc5a4363e877b508f612eb4e1)  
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

[GitHub Actions run #4, attempt 2](https://github.com/tahamoeini/skills/actions/runs/50350724685) passed on commit `351cdf2`:

| Job | Result |
|---|---|
| Ubuntu, Python 3.11 and 3.12 | Pass |
| Windows, Python 3.11 and 3.12 | Pass |
| macOS 15, Python 3.11 and 3.12 | Pass; the first Python 3.11 attempt was canceled before execution and the isolated rerun passed |
| Linux OverlayFS regression suite | Pass |
| Gitleaks and `pip-audit` security job | Pass |

The run was triggered by a push. Gitleaks therefore scanned the pushed commit range; fetching the complete checkout did not make this a full-history scan. Run the workflow manually to scan the entire Git history before publishing. The final documentation-only commit must also pass its push-triggered Gitleaks scan. `pip-audit` passed for the root and two skill-level requirement files declared in the workflow.

## Evaluation limits

All 38 packages remain beta. The repository has designed activation cases, but no new runs were made on external agent hosts or models during this maintenance. The catalog therefore does not claim measured activation rates, output quality, safety effectiveness or universal host compatibility. Local code and metadata checks establish repository consistency only.
