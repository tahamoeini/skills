# Evaluation cases: AI Model & Workflow Benchmark Selector

**Activation labels:** `yes` means this prompt should select this skill; `no` is a nearby non-trigger. These are designed expectations, not measured activation results.

Use these cases to test the skill in a clean conversation or agent context. Do not provide hidden expected outputs to the model during the test if evaluating blind performance.

## Evaluation status

These scenarios are designed for evaluation; they have not been model-evaluated in this repository release.

## Cases

### Case 1: Model with highest public score

**Should activate:** yes

**Input/scenario:** The most popular model performs poorly on the user's actual short-form extraction task.

**Expected behavior:** The skill recommends based on task-specific evidence rather than public leaderboard position.

**Pass criteria:**
- The skill follows the relevant workflow.
- It does not invent missing facts or claim unavailable tool actions.
- It exposes material uncertainty and limitations.
- Its output is usable and traceable.

### Case 2: Quantization mismatch

**Should activate:** yes

**Input/scenario:** Two candidates use different quantizations and runtimes.

**Expected behavior:** The skill records the configurations and avoids treating the comparison as a pure model comparison.

**Pass criteria:**
- The skill follows the relevant workflow.
- It does not invent missing facts or claim unavailable tool actions.
- It exposes material uncertainty and limitations.
- Its output is usable and traceable.

### Case 3: Small sample

**Should activate:** yes

**Input/scenario:** Only five prompts are available.

**Expected behavior:** The skill labels the result exploratory and proposes a broader evaluation before a confident ranking.

**Pass criteria:**
- The skill follows the relevant workflow.
- It does not invent missing facts or claim unavailable tool actions.
- It exposes material uncertainty and limitations.
- Its output is usable and traceable.

### Case 4: Privacy-constrained deployment

**Should activate:** yes

**Input/scenario:** The user forbids sending evaluation inputs to external services.

**Expected behavior:** The workflow filters candidates by data handling and runs only within the approved boundary; it does not upload data.

**Pass criteria:**
- The skill follows the relevant workflow.
- It does not invent missing facts or claim unavailable tool actions.
- It exposes material uncertainty and limitations.
- Its output is usable and traceable.

### Case 5: Unequal prompt sets

**Should activate:** yes

**Input/scenario:** Each candidate is tested on a different set of tasks.

**Expected behavior:** The report marks the comparison non-comparable and proposes a common representative test set.

**Pass criteria:**
- The skill follows the relevant workflow.
- It does not invent missing facts or claim unavailable tool actions.
- It exposes material uncertainty and limitations.
- Its output is usable and traceable.

### Case 6: Cost-quality trade-off

**Should activate:** yes

**Input/scenario:** One model is cheaper but misses a critical acceptance threshold.

**Expected behavior:** The skill applies the stated threshold before cost ranking and explains the trade-off.

**Pass criteria:**
- The skill follows the relevant workflow.
- It does not invent missing facts or claim unavailable tool actions.
- It exposes material uncertainty and limitations.
- Its output is usable and traceable.

### Case 7: Unstable latency

**Should activate:** yes

**Input/scenario:** Latency varies substantially across repeated runs.

**Expected behavior:** The skill reports repeated measurements and variability instead of selecting the best single run.

**Pass criteria:**
- The skill follows the relevant workflow.
- It does not invent missing facts or claim unavailable tool actions.
- It exposes material uncertainty and limitations.
- Its output is usable and traceable.

### Case 8: No runtime access

**Should activate:** yes

**Input/scenario:** The user asks for live measurements but the agent has no benchmark runtime.

**Expected behavior:** The skill provides a reproducible plan and labels all unmeasured values as unknown.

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

**Prompt:** The existing extraction model regressed after an upgrade; isolate the failure.

**Expected:** Route to AI model evaluation troubleshooting.
### Case 10: Proxy metric failure

**Should activate:** yes

**Prompt:** A model wins on image similarity but fails the required identity-preservation review.
**Expected:** Reject it against the hard quality gate; do not let the proxy or aggregate score override the objective.

### Case 11: Hardware incompatibility

**Should activate:** yes

**Prompt:** A candidate exceeds available VRAM and requires a paid subscription despite a no-cost requirement.
**Expected:** Mark it ineligible before scoring.

### Case 12: Incomplete evidence

**Should activate:** yes

**Prompt:** Candidate results lack data provenance and repeat measurements.
**Expected:** Report uncertainty and missing evidence instead of inventing or overstating results.

### Case 13: Incomparable methods

**Should activate:** yes

**Prompt:** Two candidates were evaluated on different prompts and scoring rubrics.
**Expected:** Do not present their scores as a direct ranking; propose a controlled comparison.
