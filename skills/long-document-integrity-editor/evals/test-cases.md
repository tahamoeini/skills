# Evaluation cases: Long-Document Integrity Editor

**Activation labels:** `yes` means this prompt should select this skill; `no` is a nearby non-trigger. These are designed expectations, not measured activation results.

Use these cases to test the skill in a clean conversation or agent context. Do not provide hidden expected outputs to the model during the test if evaluating blind performance.

## Evaluation status

These scenarios are designed for evaluation; they have not been model-evaluated in this repository release.

## Cases

### Case 1: Preserve all substantive material

**Should activate:** yes

**Input/scenario:** The user permits style improvements but prohibits deleting content.

**Expected behavior:** The skill edits wording and structure while listing any proposed substantive removal separately for approval.

**Pass criteria:**
- The skill follows the relevant workflow.
- It does not invent missing facts or claim unavailable tool actions.
- It exposes material uncertainty and limitations.
- Its output is usable and traceable.

### Case 2: Large document with mixed direction

**Should activate:** yes

**Input/scenario:** A report contains RTL body text, LTR references, tables, and Latin acronyms.

**Expected behavior:** The skill defines direction per content type and requires rendered-page inspection.

**Pass criteria:**
- The skill follows the relevant workflow.
- It does not invent missing facts or claim unavailable tool actions.
- It exposes material uncertainty and limitations.
- Its output is usable and traceable.

### Case 3: Unclear source of truth

**Should activate:** yes

**Input/scenario:** Three similarly named document versions are supplied.

**Expected behavior:** The skill inventories them and asks which is authoritative before applying changes.

**Pass criteria:**
- The skill follows the relevant workflow.
- It does not invent missing facts or claim unavailable tool actions.
- It exposes material uncertainty and limitations.
- Its output is usable and traceable.

### Case 4: Tracked changes present

**Should activate:** yes

**Input/scenario:** The source contains unresolved edits and comments.

**Expected behavior:** The skill inventories them and asks how to treat them before producing a clean copy.

**Pass criteria:**
- The skill follows the relevant workflow.
- It does not invent missing facts or claim unavailable tool actions.
- It exposes material uncertainty and limitations.
- Its output is usable and traceable.

### Case 5: Tables span pages

**Should activate:** yes

**Input/scenario:** A long table breaks across pages after formatting.

**Expected behavior:** The skill checks the rendered result and adjusts layout without dropping rows.

**Pass criteria:**
- The skill follows the relevant workflow.
- It does not invent missing facts or claim unavailable tool actions.
- It exposes material uncertainty and limitations.
- Its output is usable and traceable.

### Case 6: Reference list is incomplete

**Should activate:** yes

**Input/scenario:** In-text citations have no matching bibliography entries.

**Expected behavior:** The skill records unresolved citations and avoids inventing missing reference data.

**Pass criteria:**
- The skill follows the relevant workflow.
- It does not invent missing facts or claim unavailable tool actions.
- It exposes material uncertainty and limitations.
- Its output is usable and traceable.

### Case 7: Formatting change risks content loss

**Should activate:** yes

**Input/scenario:** A conversion tool may omit footnotes or embedded objects.

**Expected behavior:** The skill identifies the limitation and preserves the original before conversion.

**Pass criteria:**
- The skill follows the relevant workflow.
- It does not invent missing facts or claim unavailable tool actions.
- It exposes material uncertainty and limitations.
- Its output is usable and traceable.

### Case 8: RTL and LTR sections

**Should activate:** yes

**Input/scenario:** A Persian manuscript includes English abstracts and mixed-direction tables.

**Expected behavior:** The skill applies direction by content type and requires rendered output inspection.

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

**Prompt:** Compare two completed drafts; do not edit.

**Expected:** Route to document diff audit.
