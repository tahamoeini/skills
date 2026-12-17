# Designed evaluation prompts

**Activation labels:** `yes` means this prompt should select this skill; `no` is a nearby non-trigger. These are designed expectations, not measured activation results.

These cases are design prompts, not evidence of measured model performance.

### Case 1: Template with ten required sections

**Should activate:** yes

**Prompt:** Plan a thesis pre-defense presentation. The supplied department template has ten sections in a fixed order, the thesis has five chapters, and the talk limit is 18 minutes.
**Expected:** Preserve the ten required sections/order, map thesis evidence to slides, budget total time to 18 minutes, avoid equating chapters with slides, and flag missing thesis material.

### Case 2: No institutional rubric and partial thesis

**Should activate:** yes

**Prompt:** Plan a dissertation defense from the abstract and methodology chapter only. No duration or institutional requirements were provided.
**Expected:** Label the result provisional, bound coverage to those sections, identify needed requirements and duration, avoid fabricating findings or a complete defense structure as institutionally compliant.

### Case 3: General investor pitch

**Should activate:** no

**Prompt:** Create an investor pitch deck for a startup.
**Expected:** Do not invoke thesis-defense-specific planning; route to a general pitch or presentation workflow.
