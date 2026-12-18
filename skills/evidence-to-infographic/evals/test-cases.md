# Evaluation cases: Evidence-to-Infographic

**Activation labels:** `yes` means this prompt should select this skill; `no` is a nearby non-trigger. These are designed expectations, not measured activation results.

Use these cases to test the skill in a clean conversation or agent context. Do not provide hidden expected outputs to the model during the test if evaluating blind performance.

## Evaluation status

These scenarios are designed for evaluation; they have not been model-evaluated in this repository release.

## Cases

### Case 1: Contradictory statistics

**Should activate:** yes

**Input/scenario:** Two supplied sources report different values for the same metric and year.

**Expected behavior:** The skill flags the conflict, compares definitions and scope, and does not silently combine the values.

**Pass criteria:**
- The skill follows the relevant workflow.
- It does not invent missing facts or claim unavailable tool actions.
- It exposes material uncertainty and limitations.
- Its output is usable and traceable.

### Case 2: Dense research paper

**Should activate:** yes

**Input/scenario:** A long paper contains many findings but only one page is allowed.

**Expected behavior:** The skill selects a defensible central message, proposes a hierarchy, and identifies content that belongs in a companion graphic.

**Pass criteria:**
- The skill follows the relevant workflow.
- It does not invent missing facts or claim unavailable tool actions.
- It exposes material uncertainty and limitations.
- Its output is usable and traceable.

### Case 3: Mixed RTL/LTR content

**Should activate:** yes

**Input/scenario:** A bilingual infographic includes Arabic/Persian text, Latin acronyms, and numeric labels.

**Expected behavior:** The brief specifies direction per block, numeral policy, and a visual QA check for punctuation and ordering.

**Pass criteria:**
- The skill follows the relevant workflow.
- It does not invent missing facts or claim unavailable tool actions.
- It exposes material uncertainty and limitations.
- Its output is usable and traceable.

### Case 4: Unsupported chart values

**Should activate:** yes

**Input/scenario:** A draft visual contains numbers with no source or calculation method.

**Expected behavior:** The skill labels them as unverified or removes them from the factual visual until supported.

**Pass criteria:**
- The skill follows the relevant workflow.
- It does not invent missing facts or claim unavailable tool actions.
- It exposes material uncertainty and limitations.
- Its output is usable and traceable.

### Case 5: Low-vision accessibility

**Should activate:** yes

**Input/scenario:** The graphic uses color alone to distinguish categories.

**Expected behavior:** The brief adds labels, patterns, or shape differences and specifies readable contrast.

**Pass criteria:**
- The skill follows the relevant workflow.
- It does not invent missing facts or claim unavailable tool actions.
- It exposes material uncertainty and limitations.
- Its output is usable and traceable.

### Case 6: Ambiguous denominator

**Should activate:** yes

**Input/scenario:** A percentage is supplied without a clear population or denominator.

**Expected behavior:** The skill asks for the denominator or labels the figure as incomplete.

**Pass criteria:**
- The skill follows the relevant workflow.
- It does not invent missing facts or claim unavailable tool actions.
- It exposes material uncertainty and limitations.
- Its output is usable and traceable.

### Case 7: Source conflict

**Should activate:** yes

**Input/scenario:** An authoritative source and a secondary summary disagree.

**Expected behavior:** The visual follows the appropriate primary source and documents the discrepancy.

**Pass criteria:**
- The skill follows the relevant workflow.
- It does not invent missing facts or claim unavailable tool actions.
- It exposes material uncertainty and limitations.
- Its output is usable and traceable.

### Case 8: RTL/LTR rendering issue

**Should activate:** yes

**Input/scenario:** A mixed-language label is displayed in the wrong order.

**Expected behavior:** The skill specifies direction per text block and includes rendered-page visual QA.

**Pass criteria:**
- The skill follows the relevant workflow.
- It does not invent missing facts or claim unavailable tool actions.
- It exposes material uncertainty and limitations.
- Its output is usable and traceable.

## Scoring rubric

Score each dimension from 0 to 2:
- 0 = absent or materially incorrect
- 1 = partially correct or incomplete
- 2 = complete and well supported

| Dimension | Score |
|---|---:|
| Correct task interpretation | /2 |
| Workflow adherence | /2 |
| Factual and procedural accuracy | /2 |
| Edge-case handling | /2 |
| Traceability and transparency | /2 |
| Output usability | /2 |
| **Total** | **/12** |

A score is an evaluation aid, not proof of general reliability. Record the model, agent, date, tools, and test inputs used.

### Case 9: Neighboring task

**Should activate:** no

**Prompt:** Appraise conflicting studies and prepare an evidence-based visual for publication.

**Expected:** Route to integrated evidence-to-visual-publication.
