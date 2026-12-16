# Long-Document Integrity Editor: quality gates

Use this checklist before delivering work. Mark each item as pass, fail, not applicable, or not verified.

- [ ] The original remains intact.
- [ ] Every substantive deletion or argument change is disclosed.
- [ ] Heading hierarchy is semantically correct and consistent.
- [ ] Tables, figures, captions, and references remain present and readable.
- [ ] Language direction and Unicode are preserved.
- [ ] Cross-references and table of contents are updated where supported.
- [ ] The rendered output is inspected, not just the source markup.
- [ ] The final file opens successfully in the intended application.

## Known edge cases

- Multiple candidate originals: ask which is authoritative or compare them before editing.
- Unclear heading levels: infer from document hierarchy only when evidence is strong; otherwise produce a proposed mapping.
- Large documents exceed context: process by section with a stable outline and change ledger; do not claim whole-document review after sampling.
- Scanned PDFs: use OCR cautiously and mark uncertain text for review.
- RTL/LTR mixed content: inspect the rendered result for punctuation, table direction, and numbering.
- Formatting rules conflict: prioritize explicit user rules and document the conflict.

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
