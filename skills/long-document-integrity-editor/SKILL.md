---
name: long-document-integrity-editor
description: "Edit or restructure long documents while preserving agreed content, styles, references and layout; use revision-integrity-manager when a formal baseline audit is required."
license: MIT
metadata:
  author: Taha
  version: "0.2.5"
  maturity: beta
---

# Long-Document Integrity Editor

## Tool scope and host enforcement

Read user-selected DOCX and reference files; write inventory and revised copies only at approved destinations. Preserve originals and avoid network disclosure. These are intended limits, not runtime permissions. Verify the host can enforce the stated scope and prompts; if not, offer a plan or manual instructions instead of executing helpers.

## Start here

Inventory the original and make changes in a working copy. Review a section with a table, heading, or note before applying a style change throughout. For Persian Word layout and Unicode QA, consult `persian-document-formatter-qa` if available.

Run `python scripts/inventory_docx.py draft.docx` from this skill folder for a read-only structural inventory. Inspect rendered pages for layout, reading order, and field behavior.

## Mission

Improve a long document without silently deleting substantive content, breaking its structure, or losing track of what changed.

## When to use this skill

- The document is long enough that consistency across sections matters.
- The user asks for structural editing, formatting, copyediting, or publication preparation.
- The task includes headings, tables, references, multilingual text, or multiple working versions.

## When not to use this skill

- The user requests only a short paragraph rewrite.
- The source file is corrupted or incomplete and cannot be reliably read.
- The requested change would require factual or legal validation beyond the available evidence; separate editing from verification.

## Required inputs

- Original source file and any working copy.
- Desired audience, purpose, language, style, and target format.
- Rules for preserving or changing content.
- Formatting specification, style guide, heading hierarchy, and reference style if available.
- Known exclusions, such as folders or drafts not to use.

If an essential input is missing and it materially changes the result, ask one focused question. Otherwise proceed with a clearly stated assumption. Reuse information already supplied. Assumptions are limited to reversible analysis; obtain explicit user approval for destructive changes, external disclosure of private data, or other consequential actions.

## Scope and related skills

For a long-document edit that also requires a full before/after audit and change ledger, route to `document-revision-integrity-manager` when available.

## Workflow

### 1. Establish source of truth
Identify the authoritative original, working version, reference materials, and excluded files. Do not assume the newest file is authoritative. Record file names and versions.

### 2. Create a safe working copy
Never overwrite the original. Create a separate working copy and preserve a recoverable baseline. If the file cannot be copied safely, stop before editing.

### 3. Inventory the document
Count sections, headings, paragraphs, tables, figures, footnotes, references, and pages when available. Extract the outline and identify missing or inconsistent structure.

### 4. Define the editing contract
Separate permitted edits into content, structure, style, formatting, and reference changes. Record explicit preservation rules. Ask before making substantive deletions or changing the author's position.

### 5. Build an edit plan
Prioritize structural defects, argument gaps, repetition, unclear passages, factual claims needing verification, and formatting problems. Link each planned change to a location and reason.

### 6. Edit in controlled passes
Use separate passes for structure, argument and clarity, sentence-level editing, terminology, citations, and formatting. Avoid mixing extensive content rewriting with layout changes in one opaque operation.

### 7. Preserve multilingual and technical content
Respect language-specific punctuation, directionality, Unicode, numerals, code, formulas, tables, names, and technical terminology. Do not normalize characters blindly. For a Persian DOCX, require the [shared Persian document acceptance contract](../../docs/PERSIAN-DOCUMENT-ACCEPTANCE.md): actual RTL direction, justified Persian body (right/center exceptions), no left-aligned Persian text, and Word proofing-language review for spaces/punctuation. Keep source fidelity, style inheritance and Word validation distinct from copyediting.

### 8. Apply consistent styles
Use semantic heading styles rather than visual formatting alone. Maintain heading levels, numbering, captions, cross-references, table widths, headers, footers, and page layout according to the supplied specification.

### 9. Reconcile references and internal links
Check that in-text citations, bibliography entries, figure/table references, footnotes, and cross-references remain consistent. Do not invent missing metadata.

### 10. Validate the final copy
Compare original and revised versions, inspect rendered pages, check tables and page breaks, verify the outline, and confirm that all required sections remain. Produce a change log and unresolved-issues list.


## Expected deliverables

- A source and version inventory.
- An edit plan or issue register.
- A revised copy in the requested format.
- A change log distinguishing substantive edits from formatting changes.
- A list of content removed or moved, with reasons.
- A final structural and visual QA report.
- An unresolved-issues list.

## Practical decision rules

Choose format-aware processing: DOCX styles/fields/revisions/tables, Markdown links and syntax, HTML structure/accessibility, PDF fixed layout/OCR and source edits if available. Separate content, structure, formatting, conversion and reference changes; validate rendered output and structural inventory independently.

## Quality gates

A deliverable is not complete until the relevant checks below have been addressed:

- The original remains intact.
- Every substantive deletion or argument change is disclosed.
- Heading hierarchy is semantically correct and consistent.
- Tables, figures, captions, and references remain present and readable.
- Language direction and Unicode are preserved.
- Cross-references and table of contents are updated where supported.
- The rendered output is inspected, not just the source markup.
- The final file opens successfully in the intended application.

## Edge cases and failure handling

- Multiple candidate originals: ask which is authoritative or compare them before editing.
- Unclear heading levels: infer from document hierarchy only when evidence is strong; otherwise produce a proposed mapping.
- Large documents exceed context: process by section with a stable outline and change ledger; do not claim whole-document review after sampling.
- Scanned PDFs: use OCR cautiously and mark uncertain text for review.
- RTL/LTR mixed content: inspect the rendered result for punctuation, table direction, and numbering.
- Formatting rules conflict: prioritize explicit user rules and document the conflict.

## Example

Input: a 300-page manual with inconsistent headings and repeated sections. Output: a separate edited copy, an outline audit, a deletion/move log, and a visual inspection checklist.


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
