# Contributing

Contributions should improve practical utility, safety, clarity, or testability without introducing private information.

## Add or update a skill
1. Create or update `skills/<kebab-case-id>/SKILL.md`.
2. Follow the current [Agent Skills specification](https://agentskills.io/specification).
3. Keep the skill self-contained; add references, scripts, assets, templates, and evals only when useful.
4. Include prerequisites, activation criteria, inputs, outputs, workflow, failure handling, and safety boundaries.
5. Add at least eight meaningful behavioral scenarios with expected outcomes. Mark scenarios as designed, manually tested, or model-evaluated accurately.
6. Run collection validation and the skill's own tests.
7. Complete the privacy and metadata review before opening a pull request.

## Pull requests
Explain the user problem, behavior change, compatibility impact, test commands, actual results, and known limitations. Never claim a test passed unless it was run.

## Naming and versioning
Use stable kebab-case skill IDs. Keep each skill independently versionable where practical. Use semantic versioning for stable releases and clearly label experimental work.

## Licensing
Do not add a license or imply reuse permissions without maintainer authorization. Until a license is selected, all rights remain reserved by default.
