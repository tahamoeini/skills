# Persian Document Formatter & QA

A portable Agent Skill for auditing and safely formatting Persian-first, Arabic, and mixed right-to-left/left-to-right Microsoft Word documents. It focuses on typography and document mechanics rather than rewriting content or validating factual claims.

## What it covers

- Persian/Arabic Unicode distinctions, ZWNJ and other invisible characters
- Persian, Arabic, and Latin proofing-language assignment
- RTL/LTR paragraph and run behavior, parentheses, brackets, URLs, and citations
- RTL and Latin font slots in Word
- Persian, Arabic-Indic, and Latin numerals
- Paragraph breaks, spacing, indentation, and semantic heading styles
- Table text alignment, vertical alignment, table direction, and nested-table caveats
- References, footnotes, headers/footers, page layout, and final visual QA
- Word Wildcards, VBA helpers, and a read-only DOCX audit report

## Persian-first authoring and acceptance

For new Persian DOCX output use RTL paragraph direction and justified body paragraphs by default (right/center for appropriate short content, never left-aligned Persian prose). For edits, keep valid exceptions and repair only authorized defects. Inspect **Word proofing-language formatting on spaces, commas and periods**, including separately formatted neutral runs; Unicode glyphs and RTL visual appearance do not establish language selection. The read-only audit detects candidate style-aware direction/alignment/language issues but does not edit files or prove Word UI behavior.

See the bundled [Word formatting guidance](references/word-rtl-ooxml.md) and [Unicode policy](references/persian-unicode-policy.md) for acceptance checks.

## Quick start

1. Copy this complete skill folder into a directory supported by your agent.
2. Read `SKILL.md` and the relevant reference file before changing a document.
3. For the optional read-only DOCX audit script, install the dependency:

   ```bash
   python -m pip install -r requirements.txt
   ```

4. Run an audit without exposing document excerpts:

   ```bash
   python scripts/docx_audit.py input.docx --output audit.json
   ```

5. Run the unit tests from the skill folder:

   ```bash
   python -m unittest discover -s tests -v
   ```

6. If excerpts are needed for diagnosis, explicitly opt in:

   ```bash
   python scripts/docx_audit.py input.docx --include-samples --max-samples 3
   ```

   Audit samples may contain sensitive text. Keep the report private and remove samples before sharing it.

## Word VBA helpers

Import `scripts/word_formatters.bas` into the VBA editor (`Alt+F11` → **File > Import File**). Review the module before running any macro. The helpers operate on the current selection or format table text; the all-table macro does not change table column order. It may affect formatting in headers, footers, footnotes, endnotes, or text-frame stories if they contain tables. Do not run it if some tables must remain left-aligned.

The macros do not disable Track Changes, remove protection, or alter macro security. If Track Changes is enabled, formatting edits may be recorded. Save a working copy first.

## Important limitations

- The audit script is read-only. It does not repair DOCX files or guarantee visual correctness.
- Findings are diagnostic signals; Arabic text, identifiers, code, URLs, and intentional typography can produce false positives.
- The script inspects common WordprocessingML story parts. Embedded OLE objects and some drawing content may need separate inspection.
- Pagination, font substitution, and bidirectional punctuation must be checked in Microsoft Word or the actual target renderer.
- This skill does not verify factual claims, source existence, DOI metadata, or APA reference truth.

## Package status

Version `0.1.5`, beta. The included audit script has unit tests. VBA helpers are supplied as editable source and should be tested in a disposable copy with the target Word version before operational use.

**TAHA GENERATED** — authored and maintained by Taha. Licensed under MIT; see the repository license.
