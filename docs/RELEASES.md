# Release process

A release requires: (1) privacy and secret review, (2) specification, catalog, and metadata validation, (3) executable tests for included utilities, (4) behavioral evaluation with actual outcomes clearly distinguished from scenario definitions, (5) dependency and compatibility review, (6) archive and link verification, (7) changelog and version update, and (8) license status confirmation. Run `python scripts/validate_collection.py --run-tests` and the package unit suites. CI is a repeatable check, not proof of general model behavior or platform compatibility.

Do not publish a stable release while a known critical privacy or security issue remains open. Experimental skills must be labeled. A release report must list commands, environment, test counts, failures, skipped checks, and unverified platforms.

Generate and inspect registry changes; verify package checksums and build the standalone archives in a fresh directory. Record evaluated host/model/commit and coverage if a live evaluation is performed. Run the high-signal secret check in addition to human review, and review dependencies and their advisories. Refer to [quality](QUALITY.md) for evaluation and [installation](INSTALL.md) for package export.
