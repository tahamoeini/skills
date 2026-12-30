---
name: persian-document-formatter-qa
description: "Audit or format Persian-first and Arabic/mixed RTL/LTR Word DOCX files: language, ZWNJ, numerals, punctuation, tables, headings and layout. اصلاح اسناد ورد فارسی."
license: MIT
compatibility: Microsoft Word desktop for VBA helpers; Python with lxml for the read-only DOCX audit script.
metadata:
  author: Taha
  version: "0.1.7"
  maturity: beta
---

# Persian Document Formatter & QA

## Tool scope and host enforcement

Read the user-selected DOCX and write only a new report. Word VBA is optional and requires explicit authorization on a working copy; no network. These are intended limits, not runtime permissions. Verify the host can enforce the stated scope and prompts; if not, offer a plan or manual instructions instead of executing helpers.

## Start here

Start with the read-only audit on a copy or original input. Use Word VBA only on a working copy when desktop Word is available. Record visual QA separately from XML findings.

## Persian-first document acceptance

For all newly created Persian DOCX output and all authorized Persian formatting repairs, apply the bundled [Unicode policy](references/persian-unicode-policy.md) and [Word formatting guidance](references/word-rtl-ooxml.md). Persian paragraphs require actual RTL reading order; body prose is justified by default, with right or center alignment for valid structural exceptions, never left. Explicitly inspect Word proofing language on spaces, commas, periods and other neutral characters adjacent to Persian text; their Unicode glyphs are not language-specific. Separate language from direction, font and alignment. The script now reports style-aware likely conflicts; review/Word UI verification remains necessary. Use a separate acceptance record for each applicable story, table cell alignment (horizontal and vertical), and native application check; unknown is not a pass.

## Mission

Audit, repair, and validate Persian-first and other right-to-left Word documents without changing meaning, damaging mixed-direction text, or silently flattening document structure. Treat typography, language, direction, paragraph structure, styles, tables, and pagination as separate layers.

## Use this skill when

- A DOCX contains Persian, Arabic, or mixed RTL/LTR content and needs formatting repair or quality assurance.
- Persian and English text, numerals, parentheses, citations, URLs, or tables render inconsistently in Microsoft Word.
- The user needs a repeatable cleanup workflow, Word Wildcard pattern, VBA helper, or DOCX audit.
- A document needs a controlled RTL typography profile, table formatting, heading/style checks, or pre-publication QA.

## Do not use this skill when

- The main task is substantive rewriting, argument development, or long-document editorial restructuring; use `long-document-integrity-editor` and apply this skill only to RTL/DOCX formatting.
- The main task is bibliographic identity verification or citation reconciliation; use `reference-record-verifier`, `reference-recovery-citation-auditor`, or `citation-consistency-auditor` as appropriate.
- The input is only a scanned PDF or image. Obtain a reliable editable source or run OCR with an explicit uncertainty review first.
- The user asks for factual, legal, or scholarly validation. Formatting checks do not establish that claims or references are true.

## Required inputs and defaults

- Source DOCX and the requested scope: audit only, selected repairs, or full formatting.
- Target languages and scripts; identify whether Arabic quotations, names, or source excerpts must be preserved.
- Font names for RTL and Latin text if font replacement is requested.
- Numeral policy by context: Persian prose, English references, dates, identifiers, formulas, and URLs.
- Table, heading, reference, page-size, margin, header/footer, and pagination requirements when they are to change.

If authoring a new Persian document and no formatting rule is given, default to RTL paragraphs and justified Persian body prose (right/center for appropriate short content); assign Persian proofing language to Persian ranges including their punctuation and spaces. For edits, preserve intentional right/center/Arabic/LTR exceptions, audit existing defects, and apply only authorized corrections. Do not invent a font, page size, numeral policy, or style guide. Ask one focused question only when the missing choice blocks safe work.

## Workflow

1. **Protect the source.** Keep the original unchanged. Create a working copy, record its filename and SHA-256 when possible, and never overwrite the source. Check whether the file contains tracked changes, comments, content controls, signatures, or protection before editing.
2. **Inventory before repair.** Run `python scripts/docx_audit.py input.docx --output audit.json` when Python and the declared dependency are available. The script is read-only and refuses existing report destinations. Samples are excluded by default; use `--include-samples` only when excerpts are necessary and safe to disclose.
3. **Define the text policy.** Separate Persian prose, Arabic quotations, Latin text, identifiers, numbers, and mixed runs. Use `references/persian-unicode-policy.md`. Preserve ZWNJ (U+200C) unless a specific defect is demonstrated. Do not globally replace Arabic yeh/kaf, whitespace, diacritics, tatweel, or numerals.
4. **Choose the correct editing layer.** Use Word Find & Replace for bounded text/format matches, Word VBA for Word-specific properties, and format-aware OOXML processing for repeatable package-level work. Read `references/word-rtl-ooxml.md` before changing direction or fonts. Do not treat a paragraph's alignment, reading order, run direction, table direction, and section direction as interchangeable.
5. **Normalize only approved text.** Apply Unicode normalization or character mappings only under an explicit policy. Distinguish Arabic yeh U+064A from Persian yeh U+06CC, and Arabic kaf U+0643 from Persian kaf U+06A9. Preserve quoted Arabic and bibliographic source text unless the user authorizes a specific transformation.
6. **Repair language, fonts, direction and alignment separately.** Ensure every confirmed Persian paragraph resolves to RTL; justify Persian body paragraphs by default, right/center for suitable headings, lists and short cells, never left. Assign fa-IR to Persian text and its surrounding neutral spaces/periods/commas using verified range boundaries; protect embedded Arabic quotations and English code, URLs, identifiers or citations. Resolve style inheritance and Word language selection, including neutral-only runs. Set independent RTL/Latin font slots and complex-script size/emphasis; inspect mixed runs in Word.
7. **Repair document structure.** Use semantic heading styles and real multilevel numbering. Do not infer heading levels from bold or font size alone. Update the table of contents only after heading styles are correct.
8. **Repair tables and references contextually.** Distinguish table column direction from cell paragraph direction and vertical alignment. Preserve merged/nested cells, widths, headers, captions, footnotes, citation punctuation, DOI, and URLs. Do not claim APA compliance or reference validity from visual formatting alone.
9. **Apply page layout last.** Change paper size, margins, headers/footers, section breaks, page numbering, and keep/widow/orphan settings only against an explicit profile. Recheck pagination after font or spacing changes.
10. **Validate and report.** Re-open the output, rerun the audit, compare source and output, inspect rendered pages in the target application, and sample-check tables, references, footnotes, headers, and mixed-direction passages. Deliver the revised copy, change log, audit report, and unresolved-review list.

## Practical decision rules

Use the multilingual document QA skill for general script/locale direction and other formats; retain this specialist for Word/Persian orthography. Never transfer Persian mappings to unrelated languages or assume proofing language from script. Distinguish structured XML findings, macro execution and visual verification.

## Rules

- Default to audit-only unless the user requests generation/repair. Make changes only when requested; preview the planned scope before bulk edits.
- Do not declare a Persian DOCX complete if Persian prose resolves to left alignment or LTR, or if Word language metadata for punctuation and spaces is unverified when the target is Microsoft Word. Report missing Word UI validation explicitly.
- Preserve the original file and maintain a recoverable working copy.
- Use Word Wildcards only in Word's wildcard engine and regular expressions only in the named regex engine. Read `references/word-wildcards-regex.md` before supplying patterns.
- `^&` preserves the matched text in Word Replace; it does not itself fix direction, language, or font.
- Word's `LanguageID`, `Font.NameBi`, `Font.NameAscii`, paragraph `ReadingOrder`, `Selection.RtlPara/LtrPara`, `Table.TableDirection`, and cell `VerticalAlignment` control different properties. Select the property that corresponds to the defect.
- Do not set English-only/Arabic/identifier paragraphs RTL merely because a document is Persian-first. All confirmed Persian paragraph content must be RTL. Classify mixed passages and preserve intentional LTR runs for review.
- Do not convert every number to Persian or Latin digits. Preserve DOI, URLs, identifiers, formulas, source titles, and reference conventions unless a context-specific rule says otherwise.
- Never replace all ZWNJ characters with spaces, remove all diacritics, or strip all bidirectional controls without inspection.
- Do not silently accept/reject tracked changes, remove comments, flatten fields, unlink citations, or change macro/security settings.
- Do not claim visual correctness from XML inspection alone. Pagination, font substitution, and bidirectional rendering require a target-app render or visual inspection.
- Treat scripts as opt-in tools. Inspect their help and dependencies; do not claim execution or success unless actually run.
- Keep samples and logs privacy-safe. Do not emit full document text, personal data, or confidential material unless the user explicitly requests it and it is appropriate.

## Examples

- “Fix Persian and English text direction in this Word file” → audit first, classify paragraphs and runs, repair only supported cases, then inspect rendered pages.
- “Change the language of Persian words without changing their text” → use a bounded Word Wildcard search and `^&` replacement formatting, then verify matches; do not assume the pattern distinguishes Arabic quotations.
- “Align all tables right and vertically center the text” → use the bundled VBA helper only after confirming that right alignment is appropriate for every table; do not change table column direction unless requested.
- “Convert Arabic yeh/kaf to Persian” → identify Persian prose separately from Arabic quotations and source text; propose a bounded mapping and report ambiguous cases.
- “Clean up AI-generated Persian DOCX” → run the read-only audit, remove confirmed artifacts, repair typography and styles in separate passes, and provide a change ledger.

## Edge cases and failure handling

- **Arabic quotations in Persian prose:** preserve the quotation's orthography; do not map every Arabic yeh/kaf in the paragraph.
- **Mixed RTL/LTR paragraph:** keep paragraph direction appropriate to the dominant structure, format discrete runs carefully, and inspect punctuation visually. Do not split or rewrite text merely to force a direction flag.
- **Parentheses and brackets:** their visual order depends on the bidirectional algorithm and surrounding strong characters. Do not replace bracket glyphs globally; inspect logical text and rendered output.
- **ZWNJ, ZWJ, ZWSP, NBSP, and word joiner:** these are different code points with different behavior. Identify the exact character before replacing it.
- **Numbers and dates:** preserve the user's or style guide's convention by context; never infer that all numbers in an RTL paragraph must be Persian digits.
- **Footnotes, endnotes, headers, footers, and text boxes:** confirm that the selected tool covers each story/part. Main-body-only processing is not a whole-document repair.
- **Nested tables, merged cells, repeated headers, and tables spanning pages:** avoid blanket width/row changes and validate every affected table after rendering.
- **Tracked changes, comments, fields, content controls, embedded objects, and digital signatures:** stop or use a format-aware Word workflow if the planned operation may invalidate or discard them.
- **Protected, corrupt, encrypted, or unusually large files:** do not bypass protection or attempt risky recovery silently; report the limitation and request a supported copy.
- **Missing fonts or non-Word rendering:** document substitutions and verify in the application that will be used for final publication.

## References and bundled resources

- [Persian Unicode and typography policy](references/persian-unicode-policy.md)
- [Word RTL, OOXML, and VBA properties](references/word-rtl-ooxml.md)
- [Word Wildcards versus regular expressions](references/word-wildcards-regex.md)
- [Formatting profile example](templates/formatting-profile.example.json)
- [Audit report template](templates/audit-report.md)
- [VBA selection and table helpers](scripts/word_formatters.bas)
- [Read-only DOCX audit script](scripts/docx_audit.py)
- [Evaluation cases](evals/test-cases.md)

Read only the supporting file needed for the current task. The audit script requires `lxml`; install the pinned dependency from `requirements.txt`.

## Persian proofing language for neutral characters

Ordinary spaces (U+0020), full stops (U+002E), colons (U+003A) and other neutral marks often have identical Unicode in Persian and English. Language-constrained Find/Replace can miss an English-tagged mark even inside Persian prose. Inspect its run-level proofing language, including complex-script language; assign Persian to confirmed Persian ranges with their contextual spaces and punctuation, without replacing identical glyphs or flattening runs. Do not globally mark Latin, Arabic quotations, formulas or identifiers Persian. Default confirmed Persian paragraphs to RTL and justified body prose (right-aligned if justification is unsuitable), right/center headings and suitable centered table cells horizontally and vertically, subject to the approved template. Inspect all stories and compare to source. For other formats use multilingual-document-formatter-qa.
