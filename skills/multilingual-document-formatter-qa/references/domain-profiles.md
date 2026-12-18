# Script and language profiles

Apply the relevant language rules per paragraph or run. Do not treat script as a reliable substitute for language or locale. Preserve original text and identifiers unless a specific repair is authorized.

| Language/script profile | Review points |
|---|---|
| Persian | Contextual ZWNJ, Persian vs Arabic yeh/kaf, Persian quotation and punctuation conventions, Latin identifiers and citations. Use the Persian specialist for Word/DOCX repair. |
| Arabic | Locale, orthography, diacritics, tatweel, numeral policy, quotation and embedded Latin text. Preserve source-specific spelling and religious/legal quotations. |
| Hebrew | RTL paragraph/run order, combining marks/niqqud, punctuation and Latin/numeric sequences; do not apply Arabic character substitutions. |
| Urdu | Urdu/Persian/Arabic character distinctions, Nastaliq font support, shaping, ligatures and line-height in the actual renderer. |
| CJK | Language-specific punctuation, line breaking, ruby/vertical text where used, font fallback and mixed Latin/numeric spans. Direction is usually content/layout dependent; do not force RTL. |
| English mixed with RTL | Set direction at the correct paragraph/span/cell; inspect punctuation, parentheses, URLs, numbers and bidirectional controls in context. |
| European multilingual | Language tags, locale-specific punctuation, accents, hyphenation, quotation style and proofing dictionaries; avoid one global locale. |

## File-format profiles

- **DOCX:** inspect OOXML structure and styles, then render with the target office application when available. Keep tracked changes, fields, comments, signatures and embedded content intact.
- **PDF:** treat as fixed layout. Check text extraction, OCR confidence, reading order, font embedding and page-level visual output; edit the source when possible.
- **HTML:** use semantic language/direction metadata at the smallest appropriate element and validate in browser rendering and assistive technology where available.
- **Markdown:** preserve syntax, code, identifiers and links; use explicit language/direction only when the target renderer supports it.
- **EPUB:** check navigation, language metadata, reading order, reflow, embedded fonts and device variation using a compatible validator/reader.

No structural check alone proves visual correctness or accessibility. Load [verification fixtures](verification-fixtures.md) when planning a repeatable QA pass.
