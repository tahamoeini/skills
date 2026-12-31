# Contributing

Contributions should improve practical utility, safety, clarity, or testability without introducing private information. Follow the [catalog governance policy](docs/CATALOG-GOVERNANCE.md) for admission evidence, corrections and retirement; compare external practices in the [four-directory benchmark](docs/REFERENCE-BENCHMARKS.md) without treating popularity as quality.

## Add or update a skill

1. Create or update `skills/<kebab-case-id>/SKILL.md` and follow the current [Agent Skills specification](https://agentskills.io/specification). The frontmatter `name` must match the directory; the description must say what the skill does and when it should activate.
2. Keep the skill self-contained and use progressive disclosure: keep the main workflow concise; add references, templates, examples, or scripts only when they materially help.
3. State prerequisites, inputs, outputs, activation boundaries, workflow, failure handling, and safety requirements. Describe actual tool access; never invent agent APIs or assume network availability.
4. Add code when a task has a repeatable, deterministic operation that benefits from reliable execution (for example parsing, validation, comparison, or bounded batch changes). Prefer reviewable scripts with explicit inputs, safe defaults, dry-run, bounded paths, collision handling, clear errors, and recovery guidance. Include usage examples, dependencies, and limits. Do not add code for a judgment step that is better handled explicitly.
5. Include a small set of designed evaluation prompts per package; two to five is a practical target, with larger sets when they cover distinct triggers, boundaries, or safety cases. Label whether each prompt should activate the skill and the expected behavior; include a nearby non-trigger case where neighboring skills could overlap. Treat labels as hypotheses, not measured activation results. Do not claim a scenario passed unless evaluated.
6. Keep skills original or use material with compatible, documented rights. Learn from public repositories, but do not copy packages wholesale or remove their attribution/license. Link upstream inspiration when it materially informs the design.
7. Review privacy and security before publication: remove credentials, personal contact data, private records, employer or client details, local machine paths, internal names, and non-public examples. Replace them with generic, synthetic examples. Review code for unsafe path handling and unintended network access.
8. Add category, curated English/Persian tags and synonyms, relevant tool terms, aliases (only for a documented legacy ID) and relationships to `skills/collection.json`; keep IDs and relationship targets valid against `schemas/collection.schema.json`. Run `python scripts/build_catalog.py` to regenerate the registry, manifest, catalog, checksums and evaluation corpus; run `python scripts/validate_collection.py --run-tests`, `python scripts/run_unit_tests.py` and `python scripts/check_secrets.py`, then report commands and actual results. `scripts/check_dependencies.py` verifies standalone skill constraints against the root development set. Dependabot requirements-only pull requests regenerate the dependent catalogs, manifests and package hashes through a restricted workflow, then dispatch the full validation workflow on the updated revision. Collection CI runs checks across the supported OS/Python matrix; review scanner findings rather than dismissing them to obtain a green run. For the separate provenance and freshness view, link the package-level report described in `docs/QUALITY.md` rather than adding an unsupported quality badge.

## Pull requests

Explain the user problem, behavior change, compatibility impact, required tools/dependencies, test commands, actual results, privacy review, and known limitations. Never claim a test passed unless it was run.

Run the bidi-control scan with the rest of the quality checks. It reports directional formatting controls while allowing Persian ZWNJ and ZWJ.

## Naming and versioning

Use stable lowercase kebab-case skill IDs. Keep original skills when adding focused splits or integrated workflows. Use semantic versions and mark maturity accurately; beta does not imply production validation or compatibility with every agent platform.

## Licensing

The MIT License applies to skills, scripts, documentation, and examples. The `branding/` directory is excluded and remains all rights reserved; do not broaden its reuse rights or imply endorsement.
