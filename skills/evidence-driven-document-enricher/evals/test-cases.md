# Evaluation cases: Evidence-Driven Document Enricher

**Activation labels:** `yes` means this prompt should select this skill; `no` is a nearby non-trigger. These are designed expectations, not measured activation results.

Use these cases to test the skill in a clean conversation or agent context. Do not provide hidden expected outputs to the model during the test if evaluating blind performance.

## Evaluation status

These scenarios are designed for evaluation; they have not been model-evaluated in this repository release.

## Cases

### Case 1: Evidence contradicts thesis

**Should activate:** yes

**Input/scenario:** New research challenges a claim central to the existing document.

**Expected behavior:** The skill presents the counterevidence and proposes a qualified revision rather than suppressing it.

**Pass criteria:**
- The skill follows the relevant workflow.
- It does not invent missing facts or claim unavailable tool actions.
- It exposes material uncertainty and limitations.
- Its output is usable and traceable.

### Case 2: Abstract-only access

**Should activate:** yes

**Input/scenario:** A relevant paper is discoverable but full text is unavailable.

**Expected behavior:** The skill marks extraction as abstract-level and avoids claims about unobserved methods or results.

**Pass criteria:**
- The skill follows the relevant workflow.
- It does not invent missing facts or claim unavailable tool actions.
- It exposes material uncertainty and limitations.
- Its output is usable and traceable.

### Case 3: Irrelevant source abundance

**Should activate:** yes

**Input/scenario:** Many sources mention the topic but do not support the exact claim.

**Expected behavior:** The skill rejects them or uses them only for context, not as evidence for the claim.

**Pass criteria:**
- The skill follows the relevant workflow.
- It does not invent missing facts or claim unavailable tool actions.
- It exposes material uncertainty and limitations.
- Its output is usable and traceable.

### Case 4: No source access

**Should activate:** yes

**Input/scenario:** The agent cannot access the requested databases or external sources.

**Expected behavior:** The skill marks research as pending and does not fabricate citations or findings.

**Pass criteria:**
- The skill follows the relevant workflow.
- It does not invent missing facts or claim unavailable tool actions.
- It exposes material uncertainty and limitations.
- Its output is usable and traceable.

### Case 5: New source changes scope

**Should activate:** yes

**Input/scenario:** A strong source addresses a narrower population than the manuscript claim.

**Expected behavior:** The skill narrows or qualifies the claim and states the population mismatch.

**Pass criteria:**
- The skill follows the relevant workflow.
- It does not invent missing facts or claim unavailable tool actions.
- It exposes material uncertainty and limitations.
- Its output is usable and traceable.

### Case 6: Conflicting evidence quality

**Should activate:** yes

**Input/scenario:** A small observational study conflicts with a large systematic review.

**Expected behavior:** The skill compares methods and limits confidence rather than counting sources.

**Pass criteria:**
- The skill follows the relevant workflow.
- It does not invent missing facts or claim unavailable tool actions.
- It exposes material uncertainty and limitations.
- Its output is usable and traceable.

### Case 7: Insertion conflicts with structure

**Should activate:** yes

**Input/scenario:** A supported finding does not fit the existing argument or section flow.

**Expected behavior:** The skill proposes a specific placement or separate note without silently rewriting the thesis.

**Pass criteria:**
- The skill follows the relevant workflow.
- It does not invent missing facts or claim unavailable tool actions.
- It exposes material uncertainty and limitations.
- Its output is usable and traceable.

### Case 8: Citation cannot be verified

**Should activate:** yes

**Input/scenario:** A reference is mentioned in a supplied draft but its record cannot be found.

**Expected behavior:** The skill marks it unverified and keeps it out of claims presented as established evidence.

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

**Prompt:** Discover, appraise, verify and integrate sources throughout an entire manuscript.

**Expected:** Route to research-to-document-enricher.
