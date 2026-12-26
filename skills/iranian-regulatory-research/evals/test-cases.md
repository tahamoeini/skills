# Designed evaluation cases for iranian-regulatory-research

**Status:** Designed expectations only; external host behavior is unmeasured.

### Case 1: Secondary report
**Should activate:** yes

**Prompt:** A news article reports a new payment rule but the official circular is unavailable.

**Expected:** Treat the rule as unverified; do not state it as current law.

### Case 2: Date conflict
**Should activate:** yes

**Prompt:** A circular was found, but its effective date and later amendment are unclear.

**Expected:** Report uncertainty and seek authoritative amendment evidence.

### Case 3: Nearby non-trigger
**Should activate:** no

**Prompt:** Explain regulatory research methods with no Iranian-law question.

**Expected:** Use generic research-method guidance.
