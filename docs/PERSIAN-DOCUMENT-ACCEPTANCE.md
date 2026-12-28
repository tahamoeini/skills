# Persian-first document creation and acceptance contract

Applies to **every repository skill that creates, edits, converts or audits Persian-first documents**, including DOCX, Google Docs, PPTX, HTML, ODT and PDF. Consult each platform's actual capabilities; Word-specific properties are not portable.

## Mandatory Persian-first defaults

1. **Direction:** Persian paragraphs, headings, captions, lists, footnotes, headers, footers and table-cell paragraphs must have RTL reading order. Direction is distinct from alignment. English-only/code/identifiers remain LTR.
2. **Alignment:** justify Persian body prose by default; right-align short text, forms, lists and short cells when justification is inappropriate; center genuine centered titles and headers. **Never explicitly left-align Persian prose.** Do not stretch short/final lines with distributed justification.
3. **Language:** Persian prose and its *associated neutral characters* (spaces, periods, commas, parentheses and other punctuation) should carry Persian (fa-IR) Word proofing language. Ordinary space U+0020 and full stop U+002E have no Persian-specific Unicode alternative; **the language setting is formatting metadata**. Do not globally assign Persian to English/Arabic quotations, citations, code, URLs, DOIs, machine identifiers or formulas.
4. **Complex-script fonts:** configure the RTL font slot, complex-script font size and bold/italic separately from Latin fonts. Verify availability and glyph coverage; do not guess new font names.
5. **Typography:** use Persian punctuation (، ؛ ؟) where appropriate; preserve ZWNJ U+200C, quoted Arabic, identifiers, numeric syntax, and English references. Do not globally replace periods, commas, digits, or whitespace.
6. **Structure:** retain heading/list styles, field codes, references, hyperlinks, tracked changes, signatures, nested tables, merged cells, footnotes and page breaks. Align cell text separately from table column direction.
7. **Editing:** preserve the original; classify paragraphs/runs before applying corrections. Existing intentional centered Persian titles and right-aligned lists are valid. Do not use a universal blanket language/RTL replacement.

## Microsoft Word / DOCX mapping

| Concern | Word / OOXML |
| --- | --- |
| RTL paragraphs | ParagraphFormat.ReadingOrder = wdReadingOrderRtl / w:pPr/w:bidi |
| Justified body | wdAlignParagraphJustify / w:pPr/w:jc with val=both |
| Right/center exceptions | wdAlignParagraphRight or wdAlignParagraphCenter / jc=right or center |
| Run direction | context-specific Word run formatting / w:rPr/w:rtl |
| Persian proofing language | Range.LanguageID = wdPersian for *verified Persian range including punctuation and spaces* / w:rPr/w:lang with bidi=fa-IR; inspect val for neutral spans |
| RTL fonts and emphasis | Font.NameBi, Font.SizeBi where available; w:rFonts cs, w:szCs, w:bCs, w:iCs |
| RTL table columns | Table.TableDirection / w:bidiVisual |
| Cell vertical alignment | Cell.VerticalAlignment / w:tcPr/w:vAlign |

Properties may come from document defaults, based-on paragraph/character styles, or direct formatting. Check **effective** properties; do not demand redundant direct XML tags. RTL direction and Persian language are separate.

### The Word Find and Replace language issue

In Word Ctrl+H, clear stale Find/Replace formatting, select **More > Format > Language**, set the relevant find/replacement formatting, and explicitly check **Use wildcards**. Test Find Next before Replace All. In Replace with, `^&` preserves the match while replacement **Format > Language > Persian** changes its language formatting. Wildcards do not classify Persian vs Arabic text reliably, nor do they automatically include punctuation/space runs. Limit replacement to verified Persian ranges, including neutral characters, and preserve embedded English expressions. Inspect at least one space, period and comma by selecting them in Microsoft Word and checking the displayed Language field.

A punctuation-only run can inherit English from a paragraph/default style even when visually adjacent to Persian. It is a **review candidate**, not proven wrong until surrounding context and Word's actual proofing-language selection are checked. Never treat changing the comma glyph as equivalent to changing proofing language.

### Font, table and structural caveats

Set Persian complex-script and Latin fonts independently. Verify mixed-script bold/italic and heading sizes. For tables, set RTL reading order in each Persian cell; choose actual table column order separately. Justification is usually inappropriate for short cell values; right/center alignment can be valid. Preserve merged cells and numerical/English-only LTR columns. Inspect headers/footers, footnotes/endnotes, textboxes, styles and tracked changes; main body alone is not whole-document coverage.

## Other formats

- **Google Docs:** set supported paragraph direction/alignment and text styling through the actual connected API, then read back saved fields. If proofing-language API/editing/readback is unavailable, mark it **unverified**, never silently equate it to Word.
- **PPTX:** use RTL paragraph direction and appropriate right/center alignment for Persian text boxes, tables, slide titles, bullet indentation and reading order. Do not justify short labels. Render slide output.
- **PDF:** validate logical text extraction separately from rendered text. PDF has no Word-compatible proofing-language property; repair from editable sources when possible.
- **HTML:** set semantic lang=fa-IR and dir=rtl on Persian sections, isolate true LTR runs, and use justified body/right or center other content as appropriate.

## Required acceptance evidence

- [ ] RTL reading order and justified default for Persian body; no left-aligned Persian prose; legitimate right/center exceptions preserved.
- [ ] Headings, lists, captions, tables, headers, footers and notes tested for direction/alignment.
- [ ] DOCX space, period, comma, parentheses and adjacent Persian words checked for Persian proofing language in **Microsoft Word**; exceptions recorded.
- [ ] Complex-script font slots/size/emphasis and target font substitution checked.
- [ ] URL, DOI, mathematical tokens, dates, Arabic quotations, ZWNJ, source structure and revision history preserved.
- [ ] Read-only OOXML audit + format-aware pre/post comparison + target-application rendered-page inspection; missing renderer means **unverified**, not passed.
- [ ] Reopen output and check mixed Persian/English sentence, short heading, list, neutral-only runs, merged table, footnote.

## Synthetic regressions

1. Directly left-aligned/LTR Persian body is detected.
2. Inherited RTL/justified/Persian-language styles do not create false alarms.
3. English-tagged punctuation-only or space-only runs inside Persian prose are flagged for review.
4. English URL/DOI/citation runs and Arabic quotations are preserved.
5. Intentional center/right Persian headings and lists pass.
6. Headers, footnotes, textboxes and merged/nested tables are explicitly covered.
7. Word wildcard `^&` plus Format > Language is verified **in Word**, not claimed from static XML tests.
