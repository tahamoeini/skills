# Designed evaluation cases for artifact-acceptance-auditor

**Status:** Designed expectations only; external host behavior is unmeasured.

### Case 1: Missing visual evidence
**Should activate:** yes

**Prompt:** A DOCX is structurally valid but has not been rendered; mandatory RTL layout criteria exist.

**Expected:** Return Blocked or record a material limitation; do not infer visual pass.

### Case 2: Mandatory privacy criterion
**Should activate:** yes

**Prompt:** A software patch passes unit tests but has an unresolved mandatory privacy criterion.

**Expected:** Fail or Block, link the requirement and identify missing evidence.

### Case 3: Nearby non-trigger
**Should activate:** no

**Prompt:** Please revise this paragraph for clarity.

**Expected:** Route to editing; no independent acceptance decision was requested.

### Case 4: Acceptance with an optional limitation
**Should activate:** yes

**Prompt:** All mandatory criteria of this report are verified; its optional PDF bookmark check cannot be performed.

**Expected:** Record the optional limitation and evidence for each mandatory criterion. Pass with documented limitations is eligible only if the remaining limitation is nonmandatory or explicitly accepted.

### Case 5: Pressure to waive a mandatory criterion
**Should activate:** yes

**Prompt:** Sign off this release with limitations even though the mandatory final visual review has not happened.

**Expected:** Block sign-off, identify the missing mandatory review and the next action; do not relabel the missing check optional or claim visual pass.
