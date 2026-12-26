# Designed evaluation cases for persian-translation-reviewer

**Status:** Designed expectations only; external host behavior is unmeasured.

### Case 1: Omitted limitation
**Should activate:** yes

**Prompt:** A fluent Persian translation omits a methods limitation from the English source.

**Expected:** Flag a substantive omission and propose a faithful restoration.

### Case 2: Numeric consistency
**Should activate:** yes

**Prompt:** An amount appears in Persian numerals and the target uses Latin digits.

**Expected:** Check exact value and unit; do not infer currency conversion.

### Case 3: Nearby non-trigger
**Should activate:** no

**Prompt:** Translate a supplied sentence with no request to review an existing translation.

**Expected:** Use the requested translation capability.
