# Release process

Before publishing a collection version:

1. Review every added and changed file for privacy, secrets, copied material and licensing.
2. Run `python -m pip install -r requirements-dev.txt` and `python scripts/check_dependencies.py`.
3. Run `python scripts/build_catalog.py --check`, `python scripts/validate_collection.py --run-tests`, `python scripts/run_unit_tests.py`, and `python scripts/check_secrets.py`.
4. Confirm the full CI matrix and pip-audit dependency scan. Then manually dispatch the validation workflow from the reviewed `main` commit; this runs Gitleaks without a push-range limit and scans the full Git history. Review findings and resolve or explicitly document them. Treat CI as repeatable checks, not proof of general model behavior or platform compatibility.
5. Review the generated catalog, registry, schemas, manifest, evaluation cases, and package hashes. Serve the static page as documented in [WEBSITE.md](WEBSITE.md) and verify that the registry, collection version, search, filters and package links match the candidate. Build and inspect archives in a fresh directory.
6. Update the changelog and collection version. Keep skill maturity accurate; a version bump does not establish empirical quality.
7. Write a release report with commands, environment, test counts, failures, skipped checks and unverified platforms.

If GitHub Pages is configured for the repository, inspect the published page after deployment on desktop and mobile and record the URL/revision. If the page or deployment settings cannot be reached, mark publication as unverified; a passing local preview does not prove that a site was deployed.

Do not promote a skill to stable while a known critical privacy or security issue remains open. Experimental packages must be labeled. Record actual host/model/revision evaluation results only when those runs have been performed and reviewed. Do not present designed prompts as observed outcomes.

Create the GitHub release from the reviewed main commit and tag it `v<version>`. Link the release report and changelog. If the release UI or permissions are unavailable, leave the commit ready and report the exact blocker rather than claiming that a tag or release exists.
