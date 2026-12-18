# Evaluation cases: Complex Workflow Mapper

**Activation labels:** `yes` means this prompt should select this skill; `no` is a nearby non-trigger. These are designed expectations, not measured activation results.

Use these cases to test the skill in a clean conversation or agent context. Do not provide hidden expected outputs to the model during the test if evaluating blind performance.

## Evaluation status

These scenarios are designed for evaluation; they have not been model-evaluated in this repository release.

## Cases

### Case 1: Timeout after external request

**Should activate:** yes

**Input/scenario:** A process calls an external service and receives no response.

**Expected behavior:** The skill models an unknown outcome separately from a confirmed failure and asks how duplicate execution is prevented.

**Pass criteria:**
- The skill follows the relevant workflow.
- It does not invent missing facts or claim unavailable tool actions.
- It exposes material uncertainty and limitations.
- Its output is usable and traceable.

### Case 2: Parallel approvals

**Should activate:** yes

**Input/scenario:** Two approvals can occur independently before a process continues.

**Expected behavior:** The skill represents parallel branches and an explicit join condition.

**Pass criteria:**
- The skill follows the relevant workflow.
- It does not invent missing facts or claim unavailable tool actions.
- It exposes material uncertainty and limitations.
- Its output is usable and traceable.

### Case 3: Missing process owner

**Should activate:** yes

**Input/scenario:** A failure path exists but no team is identified as responsible.

**Expected behavior:** The skill marks ownership as unresolved rather than inventing an owner.

**Pass criteria:**
- The skill follows the relevant workflow.
- It does not invent missing facts or claim unavailable tool actions.
- It exposes material uncertainty and limitations.
- Its output is usable and traceable.

### Case 4: Retry after unknown result

**Should activate:** yes

**Input/scenario:** A timeout occurs after a payment-like operation may have succeeded.

**Expected behavior:** The map models the outcome as unknown, includes reconciliation or idempotency, and avoids an unsafe blind retry.

**Pass criteria:**
- The skill follows the relevant workflow.
- It does not invent missing facts or claim unavailable tool actions.
- It exposes material uncertainty and limitations.
- Its output is usable and traceable.

### Case 5: Cancellation during processing

**Should activate:** yes

**Input/scenario:** A user cancels while an asynchronous task is in progress.

**Expected behavior:** The map shows cancellation request, completion race, final state, and user-visible result.

**Pass criteria:**
- The skill follows the relevant workflow.
- It does not invent missing facts or claim unavailable tool actions.
- It exposes material uncertainty and limitations.
- Its output is usable and traceable.

### Case 6: Missing business rule

**Should activate:** yes

**Input/scenario:** Two notes specify different thresholds for the same decision.

**Expected behavior:** The map marks the conflict as an open decision and does not choose a value.

**Pass criteria:**
- The skill follows the relevant workflow.
- It does not invent missing facts or claim unavailable tool actions.
- It exposes material uncertainty and limitations.
- Its output is usable and traceable.

### Case 7: Sensitive data boundary

**Should activate:** yes

**Input/scenario:** Personal data moves between two systems in the described process.

**Expected behavior:** The map labels the data boundary and records retention or access rules as unknown unless supplied.

**Pass criteria:**
- The skill follows the relevant workflow.
- It does not invent missing facts or claim unavailable tool actions.
- It exposes material uncertainty and limitations.
- Its output is usable and traceable.

### Case 8: Process with no failure path

**Should activate:** yes

**Input/scenario:** The supplied happy path has an external dependency but no recovery detail.

**Expected behavior:** The output calls out the missing timeout, failure owner, and recovery decision.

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

**Prompt:** Investigate an observed multi-system incident with missing settlement events.

**Expected:** Route to workflow failure analysis; do not return only a generic diagram.
