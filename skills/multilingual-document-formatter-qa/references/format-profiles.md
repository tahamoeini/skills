# Format-specific execution and verification

Use the [Persian profile](persian-typography.md) in addition to the applicable native document workflow. Do not assume every format represents proofing language, bidi direction and alignment independently.

| Format | Inspect/repair through a native or format-aware editor | Coverage and verification |
|---|---|---|
| DOCX/DOCM, legacy DOC/RTF | Word paragraph reading order and alignment; proofing language on text ranges; complex-script and Latin fonts. In DOCX inspect w:pPr/w:bidi, w:jc and w:rPr/w:lang (including bidi language), not just paragraph appearance. | Main body, headers/footers, footnotes/endnotes, comments, tables, nested cells, text boxes, captions, fields, tracked changes. Use the Persian Word specialist; legacy files require native editor or reviewed conversion. |
| PPTX/PPTM, legacy PPT | PowerPoint paragraph RTL and alignment; text-range proofing language; Latin/complex script font and actual text shaping. In DrawingML inspect a:pPr rtl/algn and a:rPr lang, including style/default inheritance. | Slides, masters/layouts, placeholders, groups, tables, text boxes, speaker notes, chart and SmartArt text and any embedded objects. Distinguish editable text from image labels. Verify slideshow and notes. Selected-text VBA helper is optional and requires desktop testing. |
| XLSX/XLSM, legacy XLS | Worksheet direction vs cell reading order vs horizontal/vertical alignment separately. Preserve formulas, rich text, numbers, number formats and validation. Do not promise per-character proofing language where unavailable. | Check every affected sheet, headers, merged cells, comments/notes, charts, conditional formatting, named ranges, printing. CSV has no native formatting or proofing metadata; keep delimiters and encoding intact. |
| Google Docs, Slides, Sheets | Verify current native API/connector or UI capabilities first; separate paragraph/cell RTL, alignment and font from language settings. | Read back saved revision; check headers/footers, tables, notes, master/layout coverage and export appearance where applicable; unsupported properties are unverified, not silently completed. |
| ODT/ODP/ODS | Native LibreOffice or compatible editor; inspect paragraph/character/style locale, writing mode and alignment independently. | Check inherited styles and text boxes, notes, tables, fields, formulas and PDF/export render. |
| PDF, scanned PDF, image | Prefer the editable source. PDF extraction or OCR may reorder characters; do not assume source proofing language can be recovered or edited. | Page-level visual review, text extraction/reading order/accessibility and font embedding when appropriate; OCR uncertainties flagged. Never claim editable replacement in raster content. |
| HTML/EPUB | Set lang=fa and dir=rtl on applicable elements; isolate foreign inline runs with semantic direction controls when needed; CSS alignment independently. | Test browser/reader, mobile, links, accessibility, lists, tables, print/EPUB render. Preserve code and markup. |
| Markdown/plain text | Preserve Unicode logical order, ZWNJ and contextual typography. No native proofing/paragraph alignment metadata; use supported rendering containers only if target dialect permits. | Inspect target renderer; never inject bidi controls indiscriminately. |
| LaTeX | Use a verified target compiler/package and appropriate Persian/RTL and Latin mechanisms; preserve macros, citations, math, code. | Compile and inspect output, bibliography, tables, pagination and PDF text extraction. |

## Read-only local audit

Run from the skill folder:

```sh
python scripts/typography_audit.py input.pptx --output audit.json
```

Standard-library Python 3.11+; no network, no macro execution, no input modifications. The helper reports Arabic-script/Persian candidate Unicode counts (including neutral marks), explicit DOCX/PPTX run language and paragraph properties, and interior neutral-only runs between Arabic-script runs. It scans selected OOXML stories and ODF XML, spreadsheet text/sheet-view flags, or UTF-8 text files (including raw Markdown, CSV, TSV and TeX). Its limits are in each report; inherited properties, protected tokens, exact language identification, chart/SmartArt/embedded text, native layout and formatting repair are not guaranteed. Missing explicit metadata may be inherited, not defective. Use native editing for actual repair. It refuses oversized, duplicate-member or encrypted ZIP inputs, DTD/entity declarations and existing report filenames. Use a new report path; no excerpts by default.

For unsupported formats, request an editable copy or use the native application and follow the same profile. Do not convert the only source or run guessed VBA/API calls. See the [PowerPoint selected-text VBA helper](../scripts/powerpoint_typography.bas) for a narrowly scoped proofing-language operation.

## Technical references

- [PowerPoint TextRange.LanguageID](https://learn.microsoft.com/en-us/office/vba/api/powerpoint.textrange.languageid)
- [Office MsoLanguageID enumeration (Farsi)](https://learn.microsoft.com/en-us/office/vba/api/office.msolanguageid)
- [Unicode bidirectional algorithm](https://www.unicode.org/reports/tr9/)
