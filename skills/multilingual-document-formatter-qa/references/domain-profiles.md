# Script and language profiles

- Arabic: choose Arabic orthography and locale-specific numeral conventions; preserve source quotations and diacritics unless the editing contract permits change.
- Persian: preserve contextual ZWNJ, distinguish Persian and Arabic yeh/kaf, avoid global replacements in quotations. Use persian-document-formatter-qa for the Word audit and tested helpers.
- Hebrew: inspect RTL paragraphs, niqqud/combining marks, and embedded Latin/numeric sequences; do not apply Arabic letter or joiner rules.
- Urdu: inspect Nastaliq font support, shaping, ligatures and mixed-script runs; verify fonts and line height in the target renderer.
- LTR mixed languages: choose locale-appropriate punctuation, spacing and proofing language; retain technical identifiers.
- DOCX: use format-aware OOXML inspection and target Word rendering. PDF: inspect as fixed layout, OCR coverage and reading order; edit source when available. Markdown/HTML: preserve syntax and use explicit direction/language only where supported.
