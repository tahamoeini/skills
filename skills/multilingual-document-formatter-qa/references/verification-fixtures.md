# Multilingual document verification fixtures

Build synthetic fixtures from the following cases before applying a broad transformation. A fixture should contain no real personal or client content.

| Fixture | What to verify |
|---|---|
| Persian prose with ZWNJ and Arabic quotation | Persian character policy is contextual; quoted Arabic is preserved |
| RTL paragraph with Latin acronym, URL, DOI and parentheses | Visual order and punctuation remain correct in the target renderer |
| Hebrew with niqqud and embedded digits | Combining marks remain attached and the sequence stays readable |
| Urdu Nastaliq with Latin identifier | Font substitution, shaping, line height and mixed direction |
| Simplified/Traditional CJK punctuation with Latin text | Language tagging, line breaks and font fallback; no forced RTL |
| European multilingual names and quotations | Correct locale/proofing, diacritics and quotation marks |
| RTL table with headers, merged cells and numeric columns | Table direction, column order, cell direction and reading order are checked separately |
| PDF/EPUB export | Extraction/reading order and the actual rendered pages/flow are inspected |

Record the source copy hash, application/renderer and version, fonts, language policy, cases checked, corrections and visual status. If the required renderer is unavailable, state that only structural checks were completed.
