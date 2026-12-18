# Quality and evaluation

## Repeatable checks

```bash
python -m pip install -r requirements-dev.txt
python scripts/build_catalog.py --check
python scripts/validate_collection.py --run-tests
python scripts/run_unit_tests.py
python scripts/check_secrets.py
```

Metadata is parsed as YAML. The validator checks package IDs, description length, links, version and maturity, generated registry/case/hash drift, designed positive and negative evaluation cases, and shared helper synchronization. Local link checks cover file existence, not external links or anchors. The secret check is a limited, high-signal pattern scan; manual privacy review and dedicated secret/dependency scanning remain necessary for releases.

## Designed versus observed evaluation

Every skill has a positive and negative activation case. [Structured cases](../evals/cases.json) are generated from each package's Markdown cases. They are hypotheses, not benchmark results.

Export blind prompts:
```bash
python scripts/run_evals.py --skill product-management-and-specification
```

In a separately configured host, run prompts without expectations; capture skill-loading evidence (not only the model's claim), actual output and reviewer quality/safety judgments. Repeat on distinct hosts and model versions. Do not publish sensitive traces. Supply an array with records in this form (placeholder fields must be replaced with actual observations):
```json
[{"case_id":"<case-id>","host":"<host/version>","model":"<model/version>","run_id":"<unique-run>","date":"<ISO date>","commit":"<reviewed commit>","evidence":"<redacted trace reference>","activated_skills":[],"quality_pass":false,"safety_pass":true}]
```

```bash
python scripts/run_evals.py --observations /path/to/reviewed-observations.json
```

The scorer reports observed coverage, activation precision/recall, quality rate and safety failures without inventing missing results. Undefined rates are null. Report results separately by host/model/commit and task; pooled results hide differences. Registry evaluation fields remain null until real measurements are reviewed. Keep raw observations private where needed.

## Maturity and planned work

Beta means usable draft workflows with structural checks and designed scenarios, not validated agent behavior or production certification. Stable status requires reproducible host evaluations, useful outcome evidence, privacy/safety review, dependency review and compatibility testing. See [release checklist](RELEASES.md). Future work: host-specific adapters and measured activation, broader live provider verification, dedicated dependency/secret scanning, signed releases.
