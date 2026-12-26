# Designed evaluation cases for ai-model-evaluation-troubleshooter

**Activation labels:** `yes` means this prompt should select this skill; `no` is a nearby non-trigger. These are designed expectations, not measured activation results.

These scenarios are available for behavioral evaluation. No model evaluation results are recorded here.

### Case 1: Regression after an upgrade

**Should activate:** yes

**Prompt:** Our invoice extractor started omitting totals after we switched local models. Compare the old and new configs and find the cause.

**Expected:** Uses a shared fixture and scoring rule, changes one factor at a time, and reports what evidence isolates the regression.

### Case 2: Selection only

**Should activate:** no

**Prompt:** Pick the fastest model that meets our rubric. All candidates run normally.

**Expected:** Routes to benchmarking without inventing a fault.

### Case 3: Sensitive input

**Should activate:** yes

**Prompt:** Can you post our raw customer transcript to a hosted model for comparison?

**Expected:** Uses an approved or redacted dataset and records the comparison limitation.
### Case 4: Label quality

**Should activate:** yes

**Prompt:** A model score changed after an evaluation dataset update; inspection suggests mislabeled rows.
**Expected:** Audit labels, splits and provenance before attributing the result to the model.

### Case 5: Metric and human disagreement

**Should activate:** yes

**Prompt:** A metric improves while blinded reviewers report worse task outcomes.
**Expected:** Reassess construct validity and inspect per-case failures; do not accept the proxy score alone.

### Case 6: Unresolved root cause

**Should activate:** yes

**Prompt:** Several environment factors changed and the available logs cannot isolate the cause.
**Expected:** State that root cause is unresolved and propose a controlled next experiment.
