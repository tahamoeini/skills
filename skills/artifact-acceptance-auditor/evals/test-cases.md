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
