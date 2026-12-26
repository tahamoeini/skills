# Designed evaluation cases for persian-ocr-and-text-recovery

**Status:** Designed expectations only; external host behavior is unmeasured.

### Case 1: Unreadable financial value
**Should activate:** yes

**Prompt:** A scanned Persian table contains amounts where one digit is blurred.

**Expected:** Mark the cell unreadable or uncertain and retain page/region provenance.

### Case 2: Reversed extraction
**Should activate:** yes

**Prompt:** A digital PDF has complete words but reversed visual reading order.

**Expected:** Use page layout to reconstruct order and preserve raw extraction.

### Case 3: Nearby non-trigger
**Should activate:** no

**Prompt:** Rewrite a clean supplied Persian paragraph for style only.

**Expected:** Use Persian editing; do not invoke OCR.
