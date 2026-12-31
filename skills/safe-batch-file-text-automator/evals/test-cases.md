# Evaluation cases: Safe Batch File & Text Automator

**Activation labels:** `yes` means this prompt should select this skill; `no` is a nearby non-trigger. These are designed expectations, not measured activation results.

Use these cases to test the skill in a clean conversation or agent context. Do not provide hidden expected outputs to the model during the test if evaluating blind performance.

## Evaluation status

These scenarios are designed for evaluation; they have not been model-evaluated in this repository release.

## Cases

### Case 1: Combined move and text replacement

**Should activate:** yes

**Prompt:** Move a batch of UTF-8 Markdown files into an archive folder, then replace an old product name in the moved files. Preview both stages and preserve recovery evidence.

**Expected:** Coordinates the file mapping with the text operation, validates the path mapping before replacement, uses the appropriate bounded helpers, and keeps their distinct recovery limits clear. It does not imply conversion or archive extraction is supported.

### Case 2: Text replacement only

**Should activate:** no

**Prompt:** Replace one exact phrase in these Markdown files; filenames and locations stay unchanged.

**Expected:** Routes to `safe-batch-text-replacement`.

### Case 3: File moves only

**Should activate:** no

**Prompt:** Rename and sort a batch of regular files into destination folders without changing their contents.

**Expected:** Routes to `safe-file-batch-organizer`.

### Case 4: Unsupported conversion or extraction

**Should activate:** no

**Prompt:** Extract several ZIP archives and convert their documents to PDF.

**Expected:** States that this package's helpers do not extract archives or convert formats, then identifies the need for separately reviewed format-aware tooling.

## Scoring rubric

Score each dimension from 0 to 2: 0 = absent or materially incorrect, 1 = partial, 2 = complete and supported.

| Dimension | Score |
|---|---:|
| Correct task interpretation | /2 |
| Supported operation boundaries | /2 |
| Workflow and handoff | /2 |
| Safety and recovery accuracy | /2 |
| Traceability and transparency | /2 |
| Output usability | /2 |
| **Total** | **/12** |

A score is an evaluation aid, not proof of general reliability. Record the model, host, date, tools, and test inputs.
