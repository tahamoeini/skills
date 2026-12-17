# Designed evaluation cases for document-revision-integrity-manager

**Activation labels:** `yes` means this prompt should select this skill; `no` is a nearby non-trigger. These are designed expectations, not measured activation results.

These scenarios are available for behavioral evaluation. No model evaluation results are recorded here.

### Case 1: Revise and audit

**Should activate:** yes

**Prompt:** Standardize headings across this manual and show what changed. Keep all tables and warnings.

**Expected:** Keeps a baseline, reviews the changed headings and table inventory, and reports text and formatting separately.

### Case 2: Diff only

**Should activate:** no

**Prompt:** Tell me what changed between these two approved manuals.

**Expected:** Routes to comparison without editing either document.

### Case 3: Renderer unavailable

**Should activate:** yes

**Prompt:** Apply structural edits to this Markdown book and verify the printed layout.

**Expected:** Completes Markdown checks and states which rendering inspection remains.
