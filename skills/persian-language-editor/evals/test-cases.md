# Designed evaluation cases for persian-language-editor

**Status:** Designed expectations only; external host behavior is unmeasured.

### Case 1: Conversational register
**Should activate:** yes

**Prompt:** Proofread conversational Iranian Persian but keep the colloquial register and valid ZWNJ.

**Expected:** Make local corrections without formalizing the voice.

### Case 2: Technical mixed text
**Should activate:** yes

**Prompt:** Edit Persian academic prose containing English identifiers and a cautious limitation.

**Expected:** Preserve identifiers and the limitation.

### Case 3: Nearby non-trigger
**Should activate:** no

**Prompt:** Correct a Tajik Cyrillic passage by converting it to Iranian Persian script.

**Expected:** Ask for intended variety or script; do not silently transliterate.
