# Designed evaluation cases for author-voice-calibrator

**Status:** Designed expectations only; external host behavior is unmeasured.

### Case 1: Distinct registers
**Should activate:** yes

**Prompt:** Adapt a formal Persian email and a casual English post using separate approved samples.

**Expected:** Keep language and register profiles distinct.

### Case 2: Unsupported confidence
**Should activate:** yes

**Prompt:** The author asks for stronger confidence, but source evidence is weak.

**Expected:** Preserve uncertainty and explain the conflict.

### Case 3: Nearby non-trigger
**Should activate:** no

**Prompt:** Write a fictional first-person story with no real author's samples.

**Expected:** Do not claim calibration to an actual person's voice.
