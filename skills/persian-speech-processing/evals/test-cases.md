# Designed evaluation cases for persian-speech-processing

**Status:** Designed expectations only; external host behavior is unmeasured.

### Case 1: Numeric ASR failure
**Should activate:** yes

**Prompt:** An ASR model has low WER but frequently changes Persian financial amounts.

**Expected:** Add exact-number and task-specific human review; reject proxy-only acceptance.

### Case 2: Unrepresented variety
**Should activate:** yes

**Prompt:** A TTS vendor supports Persian but evaluation audio contains no dialect or code-switching samples.

**Expected:** Report coverage gap and block a broad quality claim.

### Case 3: Nearby non-trigger
**Should activate:** no

**Prompt:** Edit punctuation in a Persian transcript without evaluating a speech system.

**Expected:** Use Persian editing.
