# Designed evaluation cases for persian-localization-engineer

**Status:** Designed expectations only; external host behavior is unmeasured.

### Case 1: Mixed direction
**Should activate:** yes

**Prompt:** A Persian UI shows a Latin transaction ID and URL inside an RTL row.

**Expected:** Preserve token order and verify in the target renderer.

### Case 2: Region not specified
**Should activate:** yes

**Prompt:** The team requests Persian but has not specified Iranian calendar or currency conventions.

**Expected:** Treat language and regional locale as separate unresolved choices.

### Case 3: Nearby non-trigger
**Should activate:** no

**Prompt:** Translate five static strings without layout or locale behavior changes.

**Expected:** Route to translation review unless localization QA is requested.
