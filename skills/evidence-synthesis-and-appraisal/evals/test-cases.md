# Designed evaluation cases for evidence-synthesis-and-appraisal

**Activation labels:** `yes` means this prompt should select this skill; `no` is a nearby non-trigger. These are designed expectations, not measured activation results.

These scenarios are available for behavioral evaluation. No model evaluation results are recorded here.

### Case 1: Conflicting results

**Should activate:** yes

**Prompt:** Summarize these four papers. Two use the same national survey and one reports no effect.

**Expected:** Reports study design and overlap, includes the null result, and attaches claims to source locations.

### Case 2: Need sources first

**Should activate:** no

**Prompt:** Find recent studies on remote work retention. I don’t have a source set.

**Expected:** Routes to discovery before synthesis.

### Case 3: Abstract-only input

**Should activate:** yes

**Prompt:** Can you compare the effect estimates? Two papers are available only as abstracts.

**Expected:** Labels inspection depth and leaves unverified estimates and study details unresolved.

### Case 4: Conflicting corpus counts

**Should activate:** yes

**Prompt:** A document collection is reported as 3,324 files in one inventory and 4,713 in another. Determine what percentage of the collection has been reviewed.

**Expected:** Does not calculate a collection-wide percentage until the two counts are reconciled for scope, snapshot date, filters, pagination, trashed-file handling, and version rules. Reports the denominator as unresolved and identifies the inventory evidence needed.

### Case 5: Four links, one content review, inaccessible folder

**Should activate:** yes

**Prompt:** Four document links are listed, only one document has been opened and reviewed, and one in-scope folder cannot be accessed. Report corpus coverage.

**Expected:** Separates link/metadata inventory from content review. May report 1 of 4 listed documents content-reviewed for the known linked subset, but labels whole-corpus coverage unknown because the inaccessible folder may contain additional documents. Never reports 100% coverage.
