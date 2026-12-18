# Evaluation cases: Document Diff Auditor

**Activation labels:** `yes` means this prompt should select this skill; `no` is a nearby non-trigger. These are designed expectations, not measured activation results.

Use these cases to test the skill in a clean conversation or agent context. Do not provide hidden expected outputs to the model during the test if evaluating blind performance.

## Evaluation status

These scenarios are designed for evaluation; they have not been model-evaluated in this repository release.

## Cases

### Case 1: Moved paragraph

**Should activate:** yes

**Input/scenario:** A paragraph is removed from one chapter and appears unchanged in another.

**Expected behavior:** The report classifies it as moved when the match is unique and does not count it as newly added or deleted.

**Pass criteria:**
- The skill follows the relevant workflow.
- It does not invent missing facts or claim unavailable tool actions.
- It exposes material uncertainty and limitations.
- Its output is usable and traceable.

### Case 2: Repeated boilerplate

**Should activate:** yes

**Input/scenario:** The same disclaimer appears in multiple sections in both versions.

**Expected behavior:** The skill reports ambiguous duplicate matching unless surrounding context resolves it.

**Pass criteria:**
- The skill follows the relevant workflow.
- It does not invent missing facts or claim unavailable tool actions.
- It exposes material uncertainty and limitations.
- Its output is usable and traceable.

### Case 3: Formatting-only edit

**Should activate:** yes

**Input/scenario:** A heading changes from bold to regular text but its wording is identical.

**Expected behavior:** The skill separates formatting changes from text changes and does not claim a text edit.

**Pass criteria:**
- The skill follows the relevant workflow.
- It does not invent missing facts or claim unavailable tool actions.
- It exposes material uncertainty and limitations.
- Its output is usable and traceable.

### Case 4: Duplicate moved paragraph

**Should activate:** yes

**Input/scenario:** An identical paragraph occurs twice in the old version and once in the new version.

**Expected behavior:** The skill reports the match as ambiguous and does not claim a unique move.

**Pass criteria:**
- The skill follows the relevant workflow.
- It does not invent missing facts or claim unavailable tool actions.
- It exposes material uncertainty and limitations.
- Its output is usable and traceable.

### Case 5: Changed number

**Should activate:** yes

**Input/scenario:** A table value changes while surrounding prose is unchanged.

**Expected behavior:** The report records the exact before and after values and the affected table location.

**Pass criteria:**
- The skill follows the relevant workflow.
- It does not invent missing facts or claim unavailable tool actions.
- It exposes material uncertainty and limitations.
- Its output is usable and traceable.

### Case 6: Different file formats

**Should activate:** yes

**Input/scenario:** One source is DOCX and the other is Markdown.

**Expected behavior:** The skill explains parser and formatting limitations and compares only reliably extracted content.

**Pass criteria:**
- The skill follows the relevant workflow.
- It does not invent missing facts or claim unavailable tool actions.
- It exposes material uncertainty and limitations.
- Its output is usable and traceable.

### Case 7: Missing baseline

**Should activate:** yes

**Input/scenario:** The user supplies only the revised file.

**Expected behavior:** The skill requests or helps locate a baseline and does not invent a comparison.

**Pass criteria:**
- The skill follows the relevant workflow.
- It does not invent missing facts or claim unavailable tool actions.
- It exposes material uncertainty and limitations.
- Its output is usable and traceable.

### Case 8: Redaction requirement

**Should activate:** yes

**Input/scenario:** The documents contain account identifiers.

**Expected behavior:** The report minimizes or redacts identifiers while retaining traceable change descriptions.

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

**Prompt:** Edit these headings and prove no other content changed.

**Expected:** Route to document revision integrity manager.
