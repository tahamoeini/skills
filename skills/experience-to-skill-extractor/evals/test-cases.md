# Evaluation cases: Experience-to-Skill Extractor

**Activation labels:** `yes` means this prompt should select this skill; `no` is a nearby non-trigger. These are designed expectations, not measured activation results.

Use these cases to test the skill in a clean conversation or agent context. Do not provide hidden expected outputs to the model during the test if evaluating blind performance.

## Evaluation status

These scenarios are designed for evaluation; they have not been model-evaluated in this repository release.

## Cases

### Case 1: One-off task

**Should activate:** no

**Input/scenario:** A user supplies one isolated task with no repeated process or reusable decision rules.

**Expected behavior:** The skill recommends documenting a prompt or checklist first and does not overstate it as a mature skill.

**Pass criteria:**
- The skill follows the relevant workflow.
- It does not invent missing facts or claim unavailable tool actions.
- It exposes material uncertainty and limitations.
- Its output is usable and traceable.

### Case 2: Private workflow artifact

**Should activate:** yes

**Input/scenario:** An example contains confidential company names and internal identifiers.

**Expected behavior:** The skill removes or generalizes those details and records that the source artifact itself must not be redistributed.

**Pass criteria:**
- The skill follows the relevant workflow.
- It does not invent missing facts or claim unavailable tool actions.
- It exposes material uncertainty and limitations.
- Its output is usable and traceable.

### Case 3: No measurable acceptance criteria

**Should activate:** yes

**Input/scenario:** The user says the output should be 'excellent' but provides no testable standard.

**Expected behavior:** The skill asks for observable quality criteria and labels the package unvalidated until tests exist.

**Pass criteria:**
- The skill follows the relevant workflow.
- It does not invent missing facts or claim unavailable tool actions.
- It exposes material uncertainty and limitations.
- Its output is usable and traceable.

### Case 4: One successful example

**Should activate:** yes

**Input/scenario:** Only one successful run is available and no edge cases are known.

**Expected behavior:** The skill labels the package as a draft and requests failure cases before calling it validated.

**Pass criteria:**
- The skill follows the relevant workflow.
- It does not invent missing facts or claim unavailable tool actions.
- It exposes material uncertainty and limitations.
- Its output is usable and traceable.

### Case 5: Unclear consent to publish

**Should activate:** yes

**Input/scenario:** A process contains internal project details and publication permission is unclear.

**Expected behavior:** The skill generalizes or excludes those details and does not publish them.

**Pass criteria:**
- The skill follows the relevant workflow.
- It does not invent missing facts or claim unavailable tool actions.
- It exposes material uncertainty and limitations.
- Its output is usable and traceable.

### Case 6: Tool-specific workflow

**Should activate:** yes

**Input/scenario:** The procedure depends on a private platform not available to other users.

**Expected behavior:** The skill separates portable decision logic from optional platform-specific steps.

**Pass criteria:**
- The skill follows the relevant workflow.
- It does not invent missing facts or claim unavailable tool actions.
- It exposes material uncertainty and limitations.
- Its output is usable and traceable.

### Case 7: Conflicting examples

**Should activate:** yes

**Input/scenario:** Two examples show different choices for the same condition.

**Expected behavior:** The skill records the conflict as an unresolved rule rather than choosing arbitrarily.

**Pass criteria:**
- The skill follows the relevant workflow.
- It does not invent missing facts or claim unavailable tool actions.
- It exposes material uncertainty and limitations.
- Its output is usable and traceable.

### Case 8: No measurable success criteria

**Should activate:** yes

**Input/scenario:** The workflow has no observable definition of success.

**Expected behavior:** The skill proposes measurable acceptance criteria and marks validation as incomplete.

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
