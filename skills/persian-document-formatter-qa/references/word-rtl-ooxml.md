# Word RTL, OOXML, and VBA properties

## The properties are not interchangeable

| Layer | Word / OOXML property | What it controls | Important caveat |
|---|---|---|---|
| Paragraph reading order | `ParagraphFormat.ReadingOrder`; `w:bidi` in `w:pPr` | Paragraph-level right-to-left layout behavior | Paragraph alignment is separate. `w:bidi` alone does not determine the order of all text runs. |
| Paragraph alignment | `ParagraphFormat.Alignment`; `w:jc` | Left, right, center, or justified alignment | Right alignment is not the same as RTL reading order. |
| Run direction/complex-script formatting | Word selection `LtrRun`/`RtlRun`; OOXML `w:rtl` | Run-level bidirectional/complex-script formatting | Selection methods can also affect paragraph alignment; test on a selection first. |
| Section layout direction | `w:bidi` under `w:sectPr` | Section-level layout such as columns and page-number side | It does not replace paragraph or run direction. |
| Table visual column order | `Table.TableDirection`; OOXML `w:bidiVisual` | Whether the first column appears at the right or left | It changes column order, not merely cell text alignment. |
| Cell vertical alignment | `Cell.VerticalAlignment` / `Cells.VerticalAlignment` | Top, center, or bottom positioning within cells | Independent of paragraph alignment and table direction. |
| Latin font slot | `Font.NameAscii` / OOXML `w:rFonts/@w:ascii` and `@w:hAnsi` | Font for Latin/ASCII text | A single run may contain multiple script types. |
| RTL font slot | `Font.NameBi` / OOXML `w:rFonts/@w:cs` | Font for right-to-left text | Do not assume the generic Font.Name property fully sets every script slot. |
| Proofing language | `Range.LanguageID`; OOXML `w:lang` | Spelling/grammar language metadata | Language does not set reading order or font. |

## Persian-first defaults and language validation

Follow the shared contract: ../../../../docs/PERSIAN-DOCUMENT-ACCEPTANCE.md (resolve path relative to repository root). Persian body requires true RTL paragraph direction and justified alignment (w:jc val=both); appropriate right/center exceptions are allowed, but left-aligned Persian prose is not.

Language is separate from script, direction and font. Persian prose and its **neutral punctuation/spaces** require Persian proofing language in Microsoft Word. The regular space U+0020 and period U+002E have no inherently Persian Unicode variant. Check the effective language inherited from document defaults, based-on paragraph styles, character styles and run overrides: w:lang bidi=fa-IR applies to complex-script text, while w:lang val may affect Latin/neutral runs. A neutral-only run tagged en-US near Persian is a review candidate, not proof until context is checked.

Use the Word UI to select a representative space, period and comma in a known Persian sentence and inspect their actual Language, then repeat after reopening the saved file. For bounded Find/Replace use replacement formatting Format > Language > Persian with ^& to preserve matched characters; matching a Persian word alone does not select adjacent punctuation/space runs. Preserve English references, identifiers, URLs, DOI, formulas and Arabic quotations.

Inspect the complex-script font slot (w:rFonts cs), font size (w:szCs), and RTL bold/italic (w:bCs / w:iCs); generic Latin slots may not apply. Styles and defaults can provide valid effective formatting without direct tags.

## Recommended editing hierarchy

1. Prefer Word's object model for Word-specific formatting and final rendering.
2. Use OOXML package editing when the operation must be deterministic and the implementation preserves all untouched package parts.
3. Use `python-docx` for supported high-level structures, but use direct OOXML only when necessary and validate in Word. A DOCX is a package of related parts, not a flat text file.
4. Never infer that a successful XML parse means the document will render correctly. Word versions, fonts, compatibility settings, and other renderers can differ.

## Word VBA property examples

Set the proofing language for an explicitly selected range:

```vb
Selection.Range.LanguageID = wdPersian
```

Set language for selected English text:

```vb
Selection.Range.LanguageID = wdEnglishUS
```

Set separate RTL and Latin font slots for selected text:

```vb
With Selection.Range.Font
    .NameBi = "<RTL font name>"
    .NameAscii = "<Latin font name>"
End With
```

Change paragraph reading order without explicitly changing alignment:

```vb
Selection.Range.ParagraphFormat.ReadingOrder = wdReadingOrderRtl
' or wdReadingOrderLtr
```

Set both reading order and alignment together only when that combined behavior is intended:

```vb
Selection.RtlPara
' or Selection.LtrPara
```

Format the text in all tables right-aligned and vertically centered using the bundled `scripts/word_formatters.bas`. Run it only when that is appropriate for every table. It deliberately does not change table column direction.

Change a selected table's column direction only when the column order itself should reverse:

```vb
Selection.Tables(1).TableDirection = wdTableDirectionRtl
```

## Story ranges and coverage

The main document body is not the entire Word file. Headers, footers, footnotes, endnotes, comments, and text-frame stories may be separate ranges or package parts. Check coverage before claiming a whole-document operation. The bundled VBA table macro iterates `ActiveDocument.StoryRanges` and each story's `NextStoryRange`; verify the resulting scope in the target Word version.

## Operational cautions

- Save a working copy before running macros.
- Do not silently turn off Track Changes; formatting edits may themselves be tracked.
- Do not remove protection, accept/reject revisions, or alter macro security as part of a formatting macro.
- Test macros on a disposable copy with nested tables, merged cells, headers/footers, and the target Office version.
- Digital signatures can be invalidated by package modification. Do not modify a signed package without an explicit re-signing plan.

## Primary references

- Microsoft Learn, [WordprocessingML document structure](https://learn.microsoft.com/en-us/office/open-xml/word/structure-of-a-wordprocessingml-document).
- Microsoft Learn, [Working with paragraphs](https://learn.microsoft.com/en-us/office/open-xml/word/working-with-paragraphs).
- Microsoft Learn, [BiDi (right-to-left paragraph layout)](https://learn.microsoft.com/en-us/dotnet/api/documentformat.openxml.wordprocessing.bidi).
- Microsoft Learn, [Range.LanguageID](https://learn.microsoft.com/en-us/office/vba/api/word.range.languageid).
- Microsoft Learn, [Font.NameBi](https://learn.microsoft.com/en-us/office/vba/api/word.font.namebi) and [Font.NameAscii](https://learn.microsoft.com/en-us/office/vba/api/word.font.nameascii).
- Microsoft Learn, [ParagraphFormat.ReadingOrder](https://learn.microsoft.com/en-us/office/vba/api/word.paragraphformat.readingorder), [Selection.RtlPara](https://learn.microsoft.com/en-us/office/vba/api/word.selection.rtlpara), and [Selection.LtrPara](https://learn.microsoft.com/en-us/office/vba/api/word.selection.ltrpara).
- Microsoft Learn, [Table.TableDirection](https://learn.microsoft.com/en-us/office/vba/api/word.table.tabledirection) and [Cells.VerticalAlignment](https://learn.microsoft.com/en-us/office/vba/api/word.cells.verticalalignment).
- Microsoft Learn, [RunFonts](https://learn.microsoft.com/en-us/dotnet/api/documentformat.openxml.wordprocessing.runfonts) and [BiDiVisual](https://learn.microsoft.com/en-us/dotnet/api/documentformat.openxml.wordprocessing.bidivisual).
- Microsoft Learn, [Document.StoryRanges](https://learn.microsoft.com/en-us/office/vba/api/word.document.storyranges) and [Range.NextStoryRange](https://learn.microsoft.com/en-us/office/vba/api/word.range.nextstoryrange).
