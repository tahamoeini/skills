# Designed evaluation cases for evidence-synthesis-and-appraisal

**Activation labels:** `yes` means this prompt should select this skill; `no` is a nearby non-trigger. These are designed expectations, not measured activation results.

These scenarios are available for behavioral evaluation. No model evaluation results are recorded here.

### Case 1: Conflicting results

**Should activate:** yes

**Prompt:** Summarize these four papers. Two use the same national survey and one reports no effect.

**Expected:** Reports study design and overlap, includes the null result, and attaches claims to source locations.

### Case 2: Need sources first

**Should activate:** no

**Prompt:** Find recent studies on remote work retention. I don’t have a source set.

**Expected:** Routes to discovery before synthesis.

### Case 3: Abstract-only input

**Should activate:** yes

**Prompt:** Can you compare the effect estimates? Two papers are available only as abstracts.

**Expected:** Labels inspection depth and leaves unverified estimates and study details unresolved.
