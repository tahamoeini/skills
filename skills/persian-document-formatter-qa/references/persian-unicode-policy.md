# Persian Unicode and typography policy

## Purpose

Use this policy before changing Persian, Arabic, or mixed-script text. A visual match does not guarantee identical Unicode. Conversely, different code points may be intentional because a paragraph contains Persian prose, quoted Arabic, a proper name, or source material.

## Character distinctions

| Character | Code point | Meaning / handling |
|---|---:|---|
| Space | U+0020 | Ordinary breakable space. |
| No-break space | U+00A0 | Prevents a line break; do not collapse globally. |
| Narrow no-break space | U+202F | Narrow nonbreaking separator; preserve unless a profile says otherwise. |
| ZWNJ | U+200C | Persian half-space / zero-width non-joiner; often semantically and typographically important. Preserve by default. |
| ZWJ | U+200D | Zero-width joiner; distinct from ZWNJ. Preserve by default. |
| ZWSP | U+200B | Zero-width space; not a Persian half-space. Flag for review. |
| Word joiner | U+2060 | Prevents line breaking; preserve unless its purpose is understood. |
| Arabic yeh | U+064A | Common in Arabic; may appear in Persian text imported from Arabic sources. Do not map blindly. |
| Persian yeh | U+06CC | Persian yeh. |
| Arabic kaf | U+0643 | Common in Arabic; may appear in Persian text imported from Arabic sources. Do not map blindly. |
| Persian kaf | U+06A9 | Persian kaf. |
| Persian digits | U+06F0–U+06F9 | Persian numeral glyphs. |
| Arabic-Indic digits | U+0660–U+0669 | Arabic-Indic numerals; not the same code points as Persian digits. |
| Latin digits | U+0030–U+0039 | Common in English references, identifiers, URLs, formulas, and international standards. |
| Tatweel | U+0640 | Arabic elongation character; may be intentional in quotations or typography. |

## Safe normalization rules

1. Audit first. Record the original file hash and keep an unchanged source copy.
2. NFC is the conservative default Unicode normalization form when normalization is explicitly requested. It composes canonically equivalent sequences; it is not a Persian spelling corrector.
3. Do not use NFKC by default. Compatibility normalization can change presentation or compatibility characters and may affect technical text.
4. Map U+064A to U+06CC and U+0643 to U+06A9 only in confirmed Persian prose and only under an explicit user-approved policy. Exclude Arabic quotations, Quranic text, names, source titles, and verbatim material unless approved.
5. Never globally replace U+200C with U+0020 or remove all zero-width characters. First identify the exact code point and its context.
6. Do not strip combining marks or tatweel globally. They may be required in Arabic quotations, religious text, names, linguistic examples, and source excerpts.
7. Do not convert every numeral in an RTL paragraph. Define separate rules for Persian prose, English references, dates, legal article numbers, DOI, URLs, formulas, product identifiers, and tables.
8. Do not insert left-to-right marks, right-to-left marks, or isolate controls as a universal punctuation fix. Prefer correct paragraph/run properties and verify rendered output.

## Spacing and punctuation checks

Treat these as review rules, not unconditional replacements:

- Repeated ASCII spaces may be accidental, but can also be deliberate layout artifacts.
- A space before Persian comma U+060C, semicolon U+061B, or question mark U+061F is usually suspicious; inspect context before replacing.
- Missing spaces after punctuation can be false positives in URLs, abbreviations, decimal numbers, code, and identifiers.
- Keep punctuation style consistent with the document's language and the selected editorial guide.
- Preserve punctuation inside quoted source text unless the user requests copyediting.

## Bidirectional controls

Unicode controls such as LRM U+200E, RLM U+200F, ALM U+061C, embeddings/overrides U+202A–U+202E, and isolates U+2066–U+2069 can influence visual ordering. Their presence is not automatically an error. Inspect logical character order, control pairing, and rendered appearance before editing.

## Primary Unicode references

- Unicode Consortium, [Unicode Standard Annex #9: Unicode Bidirectional Algorithm](https://www.unicode.org/reports/tr9/).
- Unicode Consortium, [Unicode Standard Annex #15: Unicode Normalization Forms](https://www.unicode.org/reports/tr15/).
- Unicode Consortium, [Arabic code chart and character names](https://www.unicode.org/charts/nameslist/n_0600.html).

## Reporting

For each normalization rule, record:

- exact source and target code points;
- eligible text scope and exclusions;
- match and change counts;
- whether the change is reversible;
- ambiguous contexts left untouched;
- post-change validation results.

## Same glyph, different proofing language

ASCII space, period, colon and exclamation mark do not require Persian-specific Unicode replacements. A language filter in a Word search may distinguish identically encoded text according to proofing-language metadata. Set the language of confirmed Persian text and contextual neutral characters without altering text. Preserve ZWNJ and nonbreaking spaces as distinct code points. Inspect actual language metadata and visual order separately; never replace all spaces or punctuation to force a Persian language setting.
