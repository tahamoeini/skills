# Reference Recovery & Citation Auditor: quality gates

Use this checklist before delivering work. Mark each item as pass, fail, not applicable, or not verified.

- [ ] Every corrected field is supported by a traceable source.
- [ ] Unverified metadata is never silently filled in.
- [ ] DOIs and URLs are checked for resolution and identity, not merely syntax.
- [ ] Duplicates are merged only when record identity is sufficiently established.
- [ ] The requested citation style and edition are stated.
- [ ] In-text citations and bibliography entries are reconciled.
- [ ] Non-English names and titles are preserved unless transliteration is requested.
- [ ] The output retains a mapping to original records.

## Known edge cases

- Broken URL: search for the title or identifier on an official domain and record the replacement evidence.
- DOI resolves to a different work: flag the mismatch; do not treat successful resolution as proof of identity.
- No author or date: use the citation style's rules for missing information only after checking the source itself.
- Multiple editions: preserve edition distinctions and ask if the intended edition is unclear.
- Institutional authors: use the official organization name from the source.
- Paywalled source: verify metadata from available authoritative records and mark full-text claims as uninspected.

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
