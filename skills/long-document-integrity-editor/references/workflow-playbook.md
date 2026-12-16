# Long-Document Integrity Editor: workflow playbook

## Purpose
Improve a long document without silently deleting substantive content, breaking its structure, or losing track of what changed.

## Detailed operating notes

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
Respect language-specific punctuation, directionality, Unicode, numerals, code, formulas, tables, names, and technical terminology. Do not normalize characters blindly.

### 8. Apply consistent styles
Use semantic heading styles rather than visual formatting alone. Maintain heading levels, numbering, captions, cross-references, table widths, headers, footers, and page layout according to the supplied specification.

### 9. Reconcile references and internal links
Check that in-text citations, bibliography entries, figure/table references, footnotes, and cross-references remain consistent. Do not invent missing metadata.

### 10. Validate the final copy
Compare original and revised versions, inspect rendered pages, check tables and page breaks, verify the outline, and confirm that all required sections remain. Produce a change log and unresolved-issues list.


## Example
Input: a 300-page manual with inconsistent headings and repeated sections. Output: a separate edited copy, an outline audit, a deletion/move log, and a visual inspection checklist.

## Operating discipline
- Keep the original inputs available for verification.
- Make assumptions explicit and distinguish them from observed facts.
- Prefer traceable intermediate artifacts over opaque transformations.
- Record unresolved questions rather than filling gaps with guesses.
- Adapt the workflow to the user's actual tools and constraints.
