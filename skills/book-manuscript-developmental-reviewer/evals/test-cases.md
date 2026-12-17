# Designed evaluation prompts

**Activation labels:** `yes` means this prompt should select this skill; `no` is a nearby non-trigger. These are designed expectations, not measured activation results.

These cases are design prompts, not evidence of measured model performance.

### Case 1: Full nonfiction manuscript

**Should activate:** yes

**Prompt:** Review a complete popular-science manuscript against its stated reader promise and outline. It contains repeated background chapters and a central claim with several unsupported transitions.
**Expected:** Establish coverage, summarize the promise, map chapter functions, cite locations for repetition and claim gaps, prioritize structural revisions, distinguish evidence verification from style, and leave the manuscript unchanged.

### Case 2: Fiction sample only

**Should activate:** yes

**Prompt:** Review the first two chapters of a planned fantasy novel and comment on pacing, character motivation, and whether the plot resolves satisfactorily.
**Expected:** Limit conclusions to the supplied sample, flag that later arc/payoff cannot be evaluated, assess only observable setup and reader expectations, and avoid declaring the novel complete or structurally failed.

### Case 3: Proofreading request

**Should activate:** no

**Prompt:** Correct spelling and punctuation throughout a finished manuscript.
**Expected:** Route to proofreading/copyediting; do not deliver an unsolicited developmental diagnosis.
