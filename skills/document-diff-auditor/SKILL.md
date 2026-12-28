---
name: document-diff-auditor
description: "Compare two existing document versions and report textual, structural or layout differences, additions/deletions and likely moves; use revision manager for editing plus audit."
license: MIT
metadata:
  author: Taha
  version: "0.2.5"
  maturity: beta
---

# Document Diff Auditor

## Tool scope and host enforcement

Read only the two user-selected files and write a new report when requested; no source edits or network. These are intended limits, not runtime permissions. Verify the host can enforce the stated scope and prompts; if not, offer a plan or manual instructions instead of executing helpers.

## Start here

Compare two preserved inputs. Start with exact matching and treat repeated identical passages as ambiguous. Label text extraction, structure comparison, and rendered inspection separately.

Run `python scripts/compare_text.py before.md after.md` from this skill folder for a JSON report. Use a format-aware extractor for DOCX or PDF and state which structures survived extraction.

## Mission

Produce a reliable, explainable account of what changed between two versions without confusing moved content with new content or silently losing context.

## When to use this skill

- The user provides an original and revised document.
- The user needs added, deleted, moved, or modified content identified.
- The user asks for a redline, change summary, version score, or audit trail.

## When not to use this skill

- Only one version is available and no historical source can be retrieved.
- The user asks for legal conclusions about the effect of changes; provide a factual comparison, not legal advice.
- The files cannot be parsed reliably; report the limitation and request a supported export.

## Required inputs

- Original and revised files, with version labels.
- Comparison scope: full document, selected sections, tables, references, or formatting.
- Whether comparison should ignore whitespace, punctuation, numbering, or formatting.
- Preferred output: summary, detailed ledger, highlighted copy, machine-readable report.

If an essential input is missing and it materially changes the result, ask one focused question. Otherwise proceed with a clearly stated assumption. Reuse information already supplied. Assumptions are limited to reversible analysis; obtain explicit user approval for destructive changes, external disclosure of private data, or other consequential actions.

## Scope and related skills

For end-to-end editing and auditing of a long document, route to `document-revision-integrity-manager` when available. The bundled `compare_text.py` helper compares extracted UTF-8 text/Markdown; it does not parse DOCX/PDF or compare layout. Use format-aware extraction/rendering for those formats and disclose conversion limits.

## Workflow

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


## Expected deliverables

- A comparison scope and method statement.
- An executive change summary.
- A detailed change ledger with before/after text and locations.
- Separate lists of additions, deletions, moves, replacements, and structural changes.
- A highlighted copy only when the output tool can preserve the source format.
- A machine-readable JSON or CSV report when requested.
- A limitations and ambiguity section.

## Practical decision rules

Select format-aware extraction for DOCX tables/fields, PDF/OCR, Markdown or HTML. Report table cells, references and layout separately where comparable. The text helper identifies unique moves only across delete/insert blocks; it can miss moves inside changed blocks and normalizes whitespace for matching. Avoid writing output over inputs.

## Quality gates

A deliverable is not complete until the relevant checks below have been addressed:

- Both source versions remain unchanged.
- The comparison covers the same intended scope.
- Moved content is checked before addition/deletion classification.
- Normalization rules are disclosed and reversible.
- Each reported change has source locations and excerpts.
- The report distinguishes text changes from formatting changes.
- Ambiguous matches are labelled rather than forced.
- The final report is spot-checked against the source files.

## Edge cases and failure handling

- Different file formats: normalize to a common representation and disclose possible conversion loss.
- Repeated identical paragraphs: use surrounding context and location; do not infer a unique move when duplicates exist.
- Large rewritten sections: report at sentence or paragraph level and preserve the original/revised excerpts.
- Tables: compare cell values and table structure separately from prose.
- Moved plus edited text: report as a likely move-and-edit only when evidence supports the match; otherwise classify as uncertain.
- Formatting-only revisions: use a format-aware comparison tool or state that the current comparison is text-only.

## Example

Input: an original policy document and a revised version. Output: a summary, a ledger of added/deleted/edited/moved paragraphs, and a highlighted copy whose markings can be traced to exact source locations.


Before running a helper, confirm its inputs and write scope. Limit reports and diffs to data appropriate for the intended audience.

## Supporting resources

- [Workflow playbook](references/workflow-playbook.md) for a more detailed walkthrough or a handoff.
- [Quality gates](references/quality-gates.md) when reviewing a final deliverable.
- [Intake template](templates/intake.md) when several inputs or constraints need tracking.
- [Deliverable template](templates/deliverable.md) when a reusable handoff is needed.
- [Evaluation cases](evals/test-cases.md)

Read supporting resources only when they are relevant to the current task. Keep the main workflow focused and use the templates as starting points, not mandatory forms.

## Persian and mixed-language artifact handoff

When creating or editing Persian content, apply the multilingual-document-formatter-qa Persian profile and the relevant format profile before delivery. Confirm Persian paragraphs are RTL; prefer justified prose, otherwise right-aligned, with right/center headings. Check contextual Persian punctuation, ordinary neutral characters' proofing language where supported, ZWNJ, appropriate fonts, mixed-script order, and suitable horizontally/vertically centered table cells. Preserve foreign-language content, formulas, links and identifiers. Reopen and render the actual artifact; distinguish verified properties from unsupported or unchecked ones.
