# v0.4.0 release verification

**Release type:** beta collection release  
**Verification date:** 2026-12-18  
**Scope:** repository tooling, generated catalog and packages; no host/model activation study

## Local checks

The release candidate was checked in the workspace with Python 3.12.16. The following completed successfully:

| Check | Result |
|---|---|
| `python scripts/build_catalog.py --check` | Pass; generated files match the curated collection source |
| `python scripts/check_dependencies.py` | Pass; collection and standalone dependency constraints align |
| `python scripts/validate_collection.py --run-tests --format json` | Pass after this report is present; 38 packages and 4 helper smoke checks |
| `python scripts/run_unit_tests.py` | Pass; 31 tests across four suites |
| `python -m compileall -q scripts skills tests` | Pass |
| `python scripts/check_secrets.py` | No high-signal matches; this local scanner is not comprehensive |
| `python scripts/package_skills.py` | Pass; all 38 ZIPs passed CRC and SHA-256 manifest checks and included the collection license |

The regression suite covers both previously published fixes, including misleading device metadata in staged moves and discovery tag scoring. It also checks installer rollback and symlink boundaries, multi-skill evaluation scoring, dependency alignment, platform-sensitive checksum handling, and new skill utilities.

## Remote CI and security scans

**Status for the first release-candidate commit:** pending. Update this section with the completed Ubuntu, Windows and macOS matrix, Linux container run, Gitleaks history scan and pip-audit results before creating the release tag. A failed or unavailable check must be recorded with its reason; do not describe it as a pass.

## Evaluation limits

All 38 packages remain beta. The repository has designed activation cases, but no new runs were made on external agent hosts or models during this maintenance. The catalog therefore does not claim measured activation rates, output quality, safety effectiveness or universal host compatibility. Local code and metadata checks establish repository consistency only.
