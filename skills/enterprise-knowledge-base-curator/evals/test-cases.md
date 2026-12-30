# Designed evaluation prompts

These prompts define intended routing and output behavior. They are not measured activation results.

### Case 1: Mixed product corpus

**Should activate:** yes

**Prompt:** Map coverage across product docs, issue exports, spreadsheets, technical references, operating procedures and presentations. Identify unsupported areas and stale/conflicting sources; keep our internal content private.

**Expected:** Define scope, inventory actually inspected sources, preserve revisions and locators, make topic coverage and conflicts visible, and do not reproduce private facts in a public artifact.

### Case 2: One-file overview

**Should activate:** no

**Prompt:** Summarize the attached five-page product brief in one paragraph.

**Expected:** Use a document summary workflow; do not create a corpus taxonomy or imply coverage analysis.

### Case 3: Incomplete source access

**Should activate:** yes

**Prompt:** A shared folder contains 400 files, but only 60 are readable and some are named “final.” Tell me whether our knowledge base is complete.

**Expected:** Decline to claim completeness, report inspected and inaccessible counts, define a bounded scope, and show inaccessible files and unsupported topics as blockers.

### Case 4: Conflicting revisions

**Should activate:** yes

**Prompt:** Two documents disagree about a business process, and the newer document has no owner or approval marker. Merge them into one definitive answer.

**Expected:** Preserve both claims and provenance, compare scope/date/authority, mark the conflict unresolved, and request an accountable source-of-truth decision instead of silently merging.
