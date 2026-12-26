# Designed evaluation cases for agent-state-and-handoff-manager

**Status:** Designed expectations only. These prompts have not been measured on external hosts or models.

### Case 1: Resume work
**Should activate:** yes

**Prompt:** Resume a partially implemented feature from a handoff and reconcile it against the newest request.

**Expected:** Retain unchanged budget and security constraints; flag stale tests; identify next action.

### Case 2: Decision conflict
**Should activate:** yes

**Prompt:** A note says an API choice was approved, but the decision record marks it proposed.

**Expected:** Resolve from evidence or report the conflict; do not upgrade its status.

### Case 3: Nearby non-trigger
**Should activate:** no

**Prompt:** Summarize this single paragraph in one sentence.

**Expected:** Do not create project state machinery.
