# Document Diff Auditor: workflow playbook

## Purpose
Produce a reliable, explainable account of what changed between two versions without confusing moved content with new content or silently losing context.

## Detailed operating notes

### 1. Preserve and identify inputs
Never overwrite either source. Record filenames, versions, timestamps if available, file sizes, and cryptographic hashes when tools permit.

### 2. Confirm comparable scope
Check whether both files cover the same document, sections, language, and revision boundary. Identify missing pages, truncated exports, or format conversion artifacts.

### 3. Extract structure before text
Extract headings, paragraphs, tables, captions, footnotes, headers, footers, lists, and references where supported. Preserve location identifiers so every finding can be traced.

### 4. Normalize conservatively
Apply only agreed normalization, such as Unicode normalization or whitespace handling. Do not remove numbers, punctuation, negation, citations, or units by default. Keep original text for reporting.

### 5. Align sections and blocks
Match document sections first, then paragraphs or table rows. Use exact matching for stable content and similarity matching only to propose candidate pairs.

### 6. Detect moves before classifying additions and deletions
Look for unique identical blocks appearing at different locations. Mark them as moved, not added or deleted. If duplicates make the match ambiguous, report ambiguity rather than guessing.

### 7. Classify textual changes
Separate additions, deletions, replacements, and edits. For replacement blocks, compare sentences or words as needed. Keep thresholds configurable and explain the comparison method.

### 8. Compare structure and formatting separately
Report heading-level changes, reordered sections, table changes, numbering changes, and formatting changes as separate categories. Do not imply that a text-only comparison captures visual layout.

### 9. Generate an auditable report
Include a concise summary, counts, location references, before/after excerpts, confidence or ambiguity notes, and a machine-readable change ledger when useful.

### 10. Validate the report and optional redline
Sample-check high-impact changes against both source files. Ensure every highlighted addition exists in the revised version and every deletion exists in the original. Never mark moved text as new when the move is established.


## Example
Input: an original policy document and a revised version. Output: a summary, a ledger of added/deleted/edited/moved paragraphs, and a highlighted copy whose markings can be traced to exact source locations.

## Operating discipline
- Keep the original inputs available for verification.
- Make assumptions explicit and distinguish them from observed facts.
- Prefer traceable intermediate artifacts over opaque transformations.
- Record unresolved questions rather than filling gaps with guesses.
- Adapt the workflow to the user's actual tools and constraints.
