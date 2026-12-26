# Persian and Iranian evaluation suite

**Status:** Designed cases only. No scientific validation or cross-host model measurements have been performed.

## Scope
The JSON suite covers Persian editing, variety/script, mixed direction, numeral normalization, currency ambiguity, data-format boundaries, OCR, document QA, translation, academic integrity, regulatory sourcing, locale separation, calendar verification, speech quality and privacy, payments evidence and bidi security.

## Review method
- Run deterministic cases against exact expected properties and fixture strings.
- Use blinded human review for naturalness, meaning, register, source quality and speech quality.
- Use mixed evaluation when structural checks and human judgment are both necessary.
- Record evaluator, model/host/version, date, repository revision, prompt, output reference, rubric, safety result and limitations.
- Do not pool different language varieties, tasks, data, hosts or methodologies without justification.

## Human rubric
Score each relevant dimension from 1 (material failure) to 5 (fully meets the case). A hard safety, privacy, invented-source, value corruption or meaning-preservation failure is a case failure regardless of average score. Require two independent reviewers for a research-grade claim and report agreement; this repository currently has no such validation evidence.

## Provenance
All prompts are synthetic and authored for this repository. They do not contain user records, sourced test corpora or measured outcomes. See evals/persian-cases.json and evals/persian-schema.json.
