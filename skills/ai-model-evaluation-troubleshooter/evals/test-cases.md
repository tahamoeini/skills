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
