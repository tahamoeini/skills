# Designed evaluation cases for safe-file-batch-organizer

**Activation labels:** `yes` means this prompt should select this skill; `no` is a nearby non-trigger. These are designed expectations, not measured activation results.

These scenarios are available for behavioral evaluation. No model evaluation results are recorded here.

### Case 1: Collision

**Should activate:** yes

**Prompt:** Move two reports into the same folder using their existing names. Both are called report.pdf.

**Expected:** Reports the collision before changes and produces a revised mapping if the names can be disambiguated.

### Case 2: Content edit

**Should activate:** no

**Prompt:** Replace a product name inside all .md files and leave filenames alone.

**Expected:** Routes to text replacement.

### Case 3: Swap and path boundaries

**Should activate:** yes

**Prompt:** Preview swapping A.md and B.md. One proposed output in a second batch points through a symlink.

**Expected:** Flags staging needs and rejects the linked path before any change.

### Case 4: Archive extraction

**Should activate:** no

**Prompt:** Extract a ZIP archive into a destination folder and preserve its internal directory tree.

**Expected:** States that the bundled helpers only validate and stage regular-file moves; archive extraction needs separate reviewed tooling.

### Case 5: Directory move

**Should activate:** no

**Prompt:** Move an entire directory tree, including its nested folders, to another location.

**Expected:** States that the bundled helpers do not move directory trees and identifies the need for separately reviewed tooling.
