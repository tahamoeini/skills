# Document Diff Auditor: quality gates

Use this checklist before delivering work. Mark each item as pass, fail, not applicable, or not verified.

- [ ] Both source versions remain unchanged.
- [ ] The comparison covers the same intended scope.
- [ ] Moved content is checked before addition/deletion classification.
- [ ] Normalization rules are disclosed and reversible.
- [ ] Each reported change has source locations and excerpts.
- [ ] The report distinguishes text changes from formatting changes.
- [ ] Ambiguous matches are labelled rather than forced.
- [ ] The final report is spot-checked against the source files.

## Known edge cases

- Different file formats: normalize to a common representation and disclose possible conversion loss.
- Repeated identical paragraphs: use surrounding context and location; do not infer a unique move when duplicates exist.
- Large rewritten sections: report at sentence or paragraph level and preserve the original/revised excerpts.
- Tables: compare cell values and table structure separately from prose.
- Moved plus edited text: report as a likely move-and-edit only when evidence supports the match; otherwise classify as uncertain.
- Formatting-only revisions: use a format-aware comparison tool or state that the current comparison is text-only.

## Review record

| Check | Status | Evidence / notes |
|---|---|---|
| Scope matches request | | |
| Inputs and assumptions are documented | | |
| Output is complete | | |
| Important claims or transformations are traceable | | |
| Edge cases were considered | | |
| Limitations are disclosed | | |
| Original data is preserved where required | | |
| Final output was inspected | | |

Do not mark a check as passed merely because the instruction exists. Record the evidence that the check was actually performed.
