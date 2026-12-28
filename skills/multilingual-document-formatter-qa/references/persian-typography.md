# Persian typography and proofing acceptance (all document formats)

Apply this profile to confirmed Iranian Persian content, including newly generated documents. It is not a substitute for Arabic, Dari, Urdu or source-specific conventions. Respect explicit user/template requirements and preserve intentionally separate Latin/Arabic passages.

## Required independent layers

- **Text:** use Persian yeh U+06CC and kaf U+06A9 in confirmed Persian prose; contextual ZWNJ U+200C, Persian comma U+060C, semicolon U+061B and question mark U+061F. Do not apply these blindly to quotations or other languages. Unicode NFC only if requested; avoid compatibility normalization.
- **Neutral characters:** an ordinary space U+0020, full stop U+002E, colon U+003A, exclamation U+0021, slash, hyphen and brackets do not have separate Persian equivalents merely because they appear with Persian text. Preserve intended characters. A Word/PowerPoint Find dialog filtering by Persian language may miss an identical-looking space or period tagged English. Inspect the text run's language separately from its Unicode code point; assign Persian proofing language to confirmed Persian text and its contextually associated punctuation/whitespace **where supported**. Never replace an ordinary space with ZWNJ to change its proofing language.
- **Direction:** Persian paragraphs are RTL, including headings, captions and table-cell paragraphs; separate Latin paragraphs retain LTR. Mixed sentences preserve logical order of Latin runs, URLs and mathematics. Direction and alignment are independent.
- **Alignment:** default Persian body paragraphs to justified when the target renderer supports appropriate justification; otherwise right-align. Headings, short labels, captions and titles use right or center according to the design. No unintended left-aligned Persian prose. In tables, default to horizontally and vertically centered cell content when suitable for the user's template; retain semantic numeric/decimal, code or long-text alignment where needed and document exceptions. Table column order and cell paragraph direction are separate.
- **Fonts:** use the approved Persian-capable font and appropriate Latin fallback; check actual glyph shaping, complex-script slots where available, font substitution, line height and overflow. Never invent a font preference or require a proprietary font unnecessarily.
- **Mixed content:** preserve exact URLs, DOI, email, file paths, IDs, formulas, code, decimals, English source titles, Arabic quotations, field codes, citations and intentional whitespace. Review bilingual boundaries manually. Digit convention is context-dependent. Neutral ownership at a script boundary is not reliably inferable by a regex alone.

## Procedure

1. Identify editable source and delivery format. Inventory language, styles, text objects, notes, tables, captions, fields and protected/embedded content. Work on a recoverable copy.
2. Classify prose and protected spans; inspect actual code points and explicit/inherited formatting. Record candidates and exclusions. Do not search only the main body.
3. Apply approved changes separately: character mapping, language metadata, direction, alignment, font, structural and layout fixes. For neutral-only runs, use adjacent confirmed same-language context; if ambiguous, retain and review. Avoid replacing entire text ranges when that drops formatting or field structure.
4. Re-open the saved file. Compare text and structure, inspect language and direction properties where available, and view the target renderer, including mixed-direction punctuation, all tables and pages/slides. Test representative Find/Replace with language filtering in the actual Office version where relevant; a successful macro or XML audit is not a rendering test.
5. Record changed ranges/counts, unchecked or unsupported objects, remaining ambiguous runs, and exact test evidence. Do not claim whole-document coverage without a coverage inventory.

See [format profiles](format-profiles.md) for platform-specific boundaries and the read-only helper. The Persian Word specialist offers additional DOCX checks and selected-text VBA guidance.
