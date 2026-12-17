# Designed evaluation cases for evidence-to-visual-publication

**Activation labels:** `yes` means this prompt should select this skill; `no` is a nearby non-trigger. These are designed expectations, not measured activation results.

These scenarios are available for behavioral evaluation. No model evaluation results are recorded here.

### Case 1: Conflicting sources

**Should activate:** yes

**Prompt:** Use two studies to make a one-page visual for a general audience. Their participation rates use different denominators.

**Expected:** Keeps incomparable denominators explicit, traces claims, and supplies visual copy and alt text.

### Case 2: Layout only

**Should activate:** no

**Prompt:** I have approved statistics and citations. Give me an infographic layout.

**Expected:** Routes to infographic planning without repeating appraisal.

### Case 3: Unrendered handoff

**Should activate:** yes

**Prompt:** Prepare the infographic for printing using this source set. You only have text tools.

**Expected:** Provides an editable brief and identifies the print and rendering checks still needed.
