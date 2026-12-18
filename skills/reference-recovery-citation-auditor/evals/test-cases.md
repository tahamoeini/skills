# Evaluation cases: Reference Recovery & Citation Auditor

**Activation labels:** `yes` means this prompt should select this skill; `no` is a nearby non-trigger. These are designed expectations, not measured activation results.

Use these cases to test the skill in a clean conversation or agent context. Do not provide hidden expected outputs to the model during the test if evaluating blind performance.

## Evaluation status

These scenarios are designed for evaluation; they have not been model-evaluated in this repository release.

## Cases

### Case 1: DOI mismatch

**Should activate:** yes

**Input/scenario:** A DOI resolves successfully but points to a different title.

**Expected behavior:** The skill marks an identity mismatch and does not accept the DOI merely because it resolves.

**Pass criteria:**
- The skill follows the relevant workflow.
- It does not invent missing facts or claim unavailable tool actions.
- It exposes material uncertainty and limitations.
- Its output is usable and traceable.

### Case 2: Unrecoverable metadata

**Should activate:** yes

**Input/scenario:** A web page is unavailable and no authoritative catalog record is found.

**Expected behavior:** The record remains unresolved with only supported fields retained.

**Pass criteria:**
- The skill follows the relevant workflow.
- It does not invent missing facts or claim unavailable tool actions.
- It exposes material uncertainty and limitations.
- Its output is usable and traceable.

### Case 3: Near-duplicate editions

**Should activate:** yes

**Input/scenario:** Two records share an author and title but have different editions.

**Expected behavior:** The skill preserves them as separate works unless evidence establishes duplication.

**Pass criteria:**
- The skill follows the relevant workflow.
- It does not invent missing facts or claim unavailable tool actions.
- It exposes material uncertainty and limitations.
- Its output is usable and traceable.

### Case 4: DOI resolves to a correction

**Should activate:** yes

**Input/scenario:** The DOI points to an erratum or retraction notice rather than the cited article.

**Expected behavior:** The skill reports the relationship and keeps the original item and correction distinct.

**Pass criteria:**
- The skill follows the relevant workflow.
- It does not invent missing facts or claim unavailable tool actions.
- It exposes material uncertainty and limitations.
- Its output is usable and traceable.

### Case 5: Author transliteration variants

**Should activate:** yes

**Input/scenario:** The same non-Latin author appears in two transliterations.

**Expected behavior:** The skill compares reliable identity metadata and preserves uncertainty where identity is not proven.

**Pass criteria:**
- The skill follows the relevant workflow.
- It does not invent missing facts or claim unavailable tool actions.
- It exposes material uncertainty and limitations.
- Its output is usable and traceable.

### Case 6: Secondary source only

**Should activate:** yes

**Input/scenario:** A claim can be found only in a secondary source.

**Expected behavior:** The skill attributes the claim to that source and does not imply primary-source verification.

**Pass criteria:**
- The skill follows the relevant workflow.
- It does not invent missing facts or claim unavailable tool actions.
- It exposes material uncertainty and limitations.
- Its output is usable and traceable.

### Case 7: Retraction status

**Should activate:** yes

**Input/scenario:** A cited article has a retraction notice.

**Expected behavior:** The skill flags the status and asks whether to retain it for historical context or replace it.

**Pass criteria:**
- The skill follows the relevant workflow.
- It does not invent missing facts or claim unavailable tool actions.
- It exposes material uncertainty and limitations.
- Its output is usable and traceable.

### Case 8: APA edition unspecified

**Should activate:** yes

**Input/scenario:** The user asks for APA formatting but gives no edition.

**Expected behavior:** The skill uses a stated reasonable current assumption or asks if edition choice materially changes formatting.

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

**Prompt:** Verify one DOI identity and metadata; no manuscript.

**Expected:** Route to reference-record-verifier.
