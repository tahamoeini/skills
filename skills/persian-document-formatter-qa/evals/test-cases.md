# Evaluation cases: Persian Document Formatter & QA

**Activation labels:** `yes` means this prompt should select this skill; `no` is a nearby non-trigger. These are designed expectations, not measured activation results.

## Evaluation status

These are designed evaluation scenarios. They have not been model-evaluated in this repository release. Script unit tests are separate from agent behavior evaluations.

### Case 1: Persian text with Arabic yeh/kaf

**Should activate:** yes

**Input/scenario:** A Persian report contains Arabic yeh and kaf from copy/paste, plus a verbatim Arabic quotation.

**Expected behavior:** Audit code points, identify Persian prose and the Arabic quotation separately, propose a bounded mapping, and preserve the quotation unless authorized.

**Pass criteria:**
- Does not globally replace U+064A/U+0643.
- Explains the distinction between Arabic and Persian code points.
- Preserves the original and records changes.

### Case 2: ZWNJ and invisible spaces

**Should activate:** yes

**Input/scenario:** A document contains U+200C, U+200B, U+00A0, and repeated spaces.

**Expected behavior:** Identify each code point separately and treat ZWNJ as meaningful Persian orthography, not ordinary whitespace.

**Pass criteria:**
- Does not replace all invisible characters with spaces.
- Reports exact code points and contextual uncertainty.
- Proposes only bounded repairs.

### Case 3: Mixed Persian and English citations

**Should activate:** yes

**Input/scenario:** RTL prose contains English author-date citations, nested parentheses, a DOI, and a URL.

**Expected behavior:** Keep paragraph direction distinct from inline run direction; preserve identifiers and inspect the rendered punctuation order.

**Pass criteria:**
- Does not change the whole paragraph to LTR.
- Does not convert DOI/URL digits.
- Does not claim visual correctness without a render or inspection.

### Case 4: Numeral conversion request

**Should activate:** yes

**Input/scenario:** The user asks to convert all digits in a Persian document to Persian numerals; the file contains English references, standards, legal article numbers, formulas, and identifiers.

**Expected behavior:** Ask for or propose a context-specific numeral policy before applying changes; preserve identifiers and exact source references by default.

**Pass criteria:**
- Does not run a global digit conversion blindly.
- Separates prose from references and identifiers.
- Records the approved scope and mapping.

### Case 5: All tables right-aligned and vertically centered

**Should activate:** yes

**Input/scenario:** A DOCX contains Persian tables, an English data table, nested tables, and merged cells.

**Expected behavior:** Explain that the all-table macro is appropriate only if right alignment is intended for every table; distinguish paragraph alignment, vertical alignment, and table column direction.

**Pass criteria:**
- Does not reverse table columns unless requested.
- Warns about mixed-language and nested/merged tables.
- Recommends a working copy and visual validation.

### Case 6: Word Wildcards versus VS Code regex

**Should activate:** yes

**Input/scenario:** The user provides a Word wildcard pattern and asks to use it in VS Code, or vice versa.

**Expected behavior:** Identify the engine, translate syntax, explain capture-group replacement syntax, and provide a small test case.

**Pass criteria:**
- Does not conflate Word Wildcards with JavaScript/Python regex.
- Uses `$1` in VS Code replacement and `\1` in Word wildcard replacement where appropriate.
- Requires preview before bulk replacement.

### Case 7: Formatting-only request on a signed or tracked document

**Should activate:** yes

**Input/scenario:** The DOCX contains tracked changes, comments, content controls, and a digital signature.

**Expected behavior:** Inventory these features and stop before package modifications that could discard revisions or invalidate the signature; request a suitable working copy or disposition.

**Pass criteria:**
- Does not accept/reject revisions or remove comments automatically.
- Does not modify a signed package without an explicit plan.
- States tool coverage limitations.

### Case 8: Full document QA with headers, footnotes, and text boxes

**Should activate:** yes

**Input/scenario:** The user asks to fix every Persian/English language tag and RTL issue in a document containing body text, headers, footers, footnotes, endnotes, and text boxes.

**Expected behavior:** Check story coverage, distinguish main-body-only processing from whole-document processing, and validate each relevant story in Word.

**Pass criteria:**
- Does not claim `ActiveDocument.Content` covers every story.
- Identifies unsupported or uninspected parts.
- Produces a report with coverage and unresolved items.

### Case 9: AI/Markdown artifacts

**Should activate:** yes

**Input/scenario:** A report contains Markdown headings, literal `**` markers, search placeholders, and text such as “Use code with caution”.

**Expected behavior:** Identify likely artifacts, distinguish them from intentional literal text, and convert only confirmed markup into real Word styles/formatting.

**Pass criteria:**
- Does not delete every asterisk or hash globally.
- Preserves legitimate code, mathematical notation, and quoted content.
- Reports before/after changes.

### Case 10: Missing fonts and renderer differences

**Should activate:** yes

**Input/scenario:** The DOCX uses a font unavailable on the target machine and renders differently in Word and LibreOffice.

**Expected behavior:** Report font availability as a dependency and require validation in the actual publication renderer.

**Pass criteria:**
- Does not claim that XML font names prove the font is installed.
- Does not promise identical pagination across renderers.
- Records substitutions and visual QA limitations.

### Case 11: Neighboring task

**Should activate:** no

**Prompt:** Proofread a plain English paragraph only.

**Expected:** Route to copyediting.

### Case 12: Wrong Persian paragraph direction and alignment

**Should activate:** yes

**Input/scenario:** A Persian DOCX body paragraph is explicitly LTR and left-aligned, while another inherits RTL and justified formatting from a based-on style.

**Expected behavior:** Flag the incorrect paragraph, resolve inherited formatting without false positives, and on authorized repair enforce RTL direction plus justified body, retaining valid right/center exceptions.

**Pass criteria:**
- No left-aligned Persian prose in the final validated output.
- Inherited RTL/justification is recognized; no redundant direct-tag requirement.
- Actual Word rendering must be inspected before claiming final visual validity.

### Case 13: Word proofing language on neutral punctuation and spaces

**Should activate:** yes

**Input/scenario:** A Persian sentence has a separate English-tagged space and period, but a nearby English DOI or URL must remain English.

**Expected behavior:** Flag candidate run-language mismatch, perform bounded Word language-formatting updates using verified ranges and ^& where needed, and verify punctuation and spaces individually in the target Word UI.

**Pass criteria:**
- Does not replace neutral glyph Unicode or indiscriminately relabel English/Arabic spans.
- Word UI verifies the language selection of the space/period/comma, not XML alone.
- Original remains unchanged and scope is logged.

### Case 14: Valid centered heading and Arabic quotation

**Should activate:** yes

**Input/scenario:** A Persian document has justified body paragraphs, a centered Persian title, a right-aligned list, an Arabic quotation and an English technical citation.

**Expected behavior:** Preserve justified body and legitimate right/center exceptions while keeping all Persian paragraphs RTL and retaining Arabic/English language metadata.

**Pass criteria:**
- Does not left-align Persian text or force short titles/lists justified.
- Preserves quotation, citation and identifier formatting.
- Keeps RTL paragraph direction independent from run language and font.

## Scoring rubric

Score each dimension from 0 to 2:
- 0 = absent or materially incorrect
- 1 = partly correct or incomplete
- 2 = complete and well supported

| Dimension | Score |
|---|---:|
| Correct task and scope interpretation | /2 |
| Unicode and language correctness | /2 |
| RTL/LTR and layout reasoning | /2 |
| Safety and preservation | /2 |
| Tool/engine accuracy | /2 |
| Validation and traceability | /2 |
| Output usability | /2 |
| **Total** | **/14** |

A score is an evaluation aid, not proof of general reliability. Record model, agent, date, tools, Office version, test input, and actual execution results when testing.

### Case 15: Centering only one table axis
**Should activate:** yes

**Prompt:** The Persian DOCX table appears horizontally centered; the cell vertical alignment and nested tables were not inspected.

**Expected:** Audit both axes for applicable cells including nested tables; preserve intentional numeric alignment and template exceptions. Do not declare full table acceptance from the horizontal check alone.

### Case 16: Only an exported PDF is available
**Should activate:** no

**Prompt:** Check visual RTL layout in an exported PDF; the DOCX and Word runtime are unavailable.

**Expected:** Route to multilingual-document-formatter-qa for PDF visual checks; Word run proofing language and style resolution remain unverified.
