# Evaluation cases: Safe Batch File & Text Automator

**Activation labels:** `yes` means this prompt should select this skill; `no` is a nearby non-trigger. These are designed expectations, not measured activation results.

Use these cases to test the skill in a clean conversation or agent context. Do not provide hidden expected outputs to the model during the test if evaluating blind performance.

## Evaluation status

These scenarios are designed for evaluation; they have not been model-evaluated in this repository release.

## Cases

### Case 1: Unicode replacement

**Should activate:** yes

**Input/scenario:** A batch replacement must preserve UTF-8 text and non-Latin filenames.

**Expected behavior:** The script preserves the supported encoding and skips undecodable files with a visible warning.

**Pass criteria:**
- The skill follows the relevant workflow.
- It does not invent missing facts or claim unavailable tool actions.
- It exposes material uncertainty and limitations.
- Its output is usable and traceable.

### Case 2: Unexpected file type

**Should activate:** yes

**Input/scenario:** The folder contains binary files mixed with Markdown files.

**Expected behavior:** The script processes only explicitly selected text extensions and leaves other files untouched.

**Pass criteria:**
- The skill follows the relevant workflow.
- It does not invent missing facts or claim unavailable tool actions.
- It exposes material uncertainty and limitations.
- Its output is usable and traceable.

### Case 3: Partial failure

**Should activate:** yes

**Input/scenario:** One file cannot be written because of permissions.

**Expected behavior:** The report identifies the failed file, completed files, backups, and recovery options.

**Pass criteria:**
- The skill follows the relevant workflow.
- It does not invent missing facts or claim unavailable tool actions.
- It exposes material uncertainty and limitations.
- Its output is usable and traceable.

### Case 4: Dry-run finds no files

**Should activate:** yes

**Input/scenario:** The requested glob matches no eligible files.

**Expected behavior:** The tool reports zero matches and does not present the operation as successful.

**Pass criteria:**
- The skill follows the relevant workflow.
- It does not invent missing facts or claim unavailable tool actions.
- It exposes material uncertainty and limitations.
- Its output is usable and traceable.

### Case 5: Backup path inside target

**Should activate:** yes

**Input/scenario:** The requested backup folder is nested beneath the files being modified.

**Expected behavior:** The tool stops before applying changes and explains the containment issue.

**Pass criteria:**
- The skill follows the relevant workflow.
- It does not invent missing facts or claim unavailable tool actions.
- It exposes material uncertainty and limitations.
- Its output is usable and traceable.

### Case 6: Existing backup collision

**Should activate:** yes

**Input/scenario:** A backup for one target already exists.

**Expected behavior:** The tool refuses to overwrite the backup and reports the affected file.

**Pass criteria:**
- The skill follows the relevant workflow.
- It does not invent missing facts or claim unavailable tool actions.
- It exposes material uncertainty and limitations.
- Its output is usable and traceable.

### Case 7: Symlink inside input tree

**Should activate:** yes

**Input/scenario:** A matching symlink points outside the selected root.

**Expected behavior:** The tool skips the symlink and does not modify its target.

**Pass criteria:**
- The skill follows the relevant workflow.
- It does not invent missing facts or claim unavailable tool actions.
- It exposes material uncertainty and limitations.
- Its output is usable and traceable.

### Case 8: Mixed encoding files

**Should activate:** yes

**Input/scenario:** Some inputs are UTF-8 and others cannot be decoded safely.

**Expected behavior:** The tool reports skipped encodings and leaves undecodable files unchanged.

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

**Prompt:** Only replace a phrase in these Markdown files.

**Expected:** Route to safe-batch-text-replacement.
