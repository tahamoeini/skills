---
name: evidence-to-infographic
description: "Turn approved facts or curated data into an infographic, visual explainer or poster with source links and accessible reading order; use integrated publication for unappraised evidence."
license: MIT
metadata:
  author: Taha
  version: "0.2.5"
  maturity: beta
---

# Evidence-to-Infographic

## Tool scope and host enforcement

Read the user-approved content model and validate it locally; no uploads or source modifications. Ask separately before externally sharing source material. These are intended limits, not runtime permissions. Verify the host can enforce the stated scope and prompts; if not, offer a plan or manual instructions instead of executing helpers.

## Start here

Start with one takeaway and a claim ledger. If there are multiple plausible denominators, resolve the denominator before choosing a chart. Spell out units, date range, and population in the visual.

Run `python scripts/validate_infographic.py assets/content-model.example.json` from this skill folder for a sample model check. Inspect the final visual separately for claims, scales, legibility, and alt text.

## Mission

Convert source material into a clear visual argument while preserving factual accuracy, traceability, accessibility, and the intended audience's ability to understand the message.

## When to use this skill

- The user asks for an infographic, poster, visual explainer, data story, process visual, or visual summary.
- The user supplies documents, research, notes, tables, or facts that need visual communication.
- The user wants a repeatable visual system or a family of consistent graphics.

## When not to use this skill

- The task requires a fully editable design file but no design tool is available; provide a structured handoff instead.
- The user asks for decorative artwork without an informational communication goal; use an appropriate image-design capability outside this collection.
- The source material is too incomplete to support the requested factual claims; identify gaps rather than inventing content.

## Required inputs

- Source files or URLs, if available.
- Intended audience, purpose, publication channel, language(s), and target dimensions.
- Required brand or style references, if any.
- Any mandatory facts, figures, labels, disclaimers, or source requirements.

If an essential input is missing and it materially changes the result, ask one focused question. Otherwise proceed with a clearly stated assumption. Reuse information already supplied. Assumptions are limited to reversible analysis; obtain explicit user approval for destructive changes, external disclosure of private data, or other consequential actions.

## Scope and related skills

When source appraisal, claim traceability, accessibility, and visual production belong in one publication workflow, route to `evidence-to-visual-publication` when available.

## Workflow

### 1. Establish the communication brief
Identify the audience, decision or understanding the visual should support, core message, publication context, language, size, and accessibility needs. If a missing detail materially changes the design, ask one focused question; otherwise state a reasonable assumption.

### 2. Inspect and inventory the source material
Read the supplied sources before designing. Extract candidate facts, definitions, figures, dates, comparisons, process steps, and caveats. Record where each item came from. Do not infer missing values.

### 3. Build a claim and source ledger
Give every material factual claim a stable ID and link it to one or more sources. Mark claims as verified, user-provided but unverified, calculated, estimated, or unresolved. Reconcile conflicting figures or show the conflict explicitly.

### 4. Choose the visual narrative
Select one primary message and a small number of supporting messages. Choose a format that fits the information: comparison, timeline, process, hierarchy, map, statistical chart, anatomy, or explanatory sequence. Do not force all content into one graphic.

### 5. Design the information architecture
Group content into sections with a clear reading order. Give each section one job. Distinguish headline, key takeaway, evidence, labels, notes, and sources. Remove repetition, not necessary qualifications.

### 6. Specify the visual system
Define canvas, grid, margins, typography hierarchy, palette, chart grammar, icon style, spacing, and image treatment. Prefer readable contrast and restrained visual complexity. Avoid encoding meaning through color alone.

### 7. Prepare production-ready content
Write concise labels and captions without changing the source meaning. Preserve units, denominators, dates, geographic scope, and uncertainty. Provide alt text and a source note. For RTL or mixed-language work, specify reading direction and numeral policy explicitly.

### 8. Hand off to the available production tool
Provide a structured design brief, layout specification, chart data, image prompts, or editable content model. Use a rendering tool only if one is available and appropriate. Never claim an image or editable file was created unless it was actually produced.

### 9. Inspect the rendered result
Check every label, number, unit, source marker, alignment, crop, contrast, text overflow, reading order, and visual hierarchy. Compare the output with the source ledger, not memory.

### 10. Deliver with traceability
Provide the final asset or production handoff, source ledger, assumptions, unresolved issues, and a concise change log. Keep the final graphic understandable without requiring the reader to inspect the source document.


## Expected deliverables

- A concise creative brief.
- A content outline and visual narrative.
- A claim-to-source ledger.
- A layout and style specification.
- Chart data and labels in a structured format where applicable.
- Alt text and source notes.
- A rendered asset only when a suitable tool actually created it.
- A QA report listing corrections and unresolved issues.

## Practical decision rules

Choose the visual form (comparison, process, timeline, hierarchy, or distribution) from the communication objective. Match chart properties to source data, mark uncertainties, and use the schema checker after installing the optional jsonschema dependency. A passing schema does not validate truth or rendered accessibility.

## Quality gates

A deliverable is not complete until the relevant checks below have been addressed:

- Every material claim has a source or is clearly labelled as user-provided, estimated, or unresolved.
- Numbers, units, dates, denominators, and comparisons match the source.
- The main message is understandable within a few seconds.
- The reading order is clear and the layout has sufficient whitespace.
- Text remains legible at the intended display size.
- Color contrast is adequate and meaning is not conveyed by color alone.
- Charts use appropriate scales and do not distort comparisons.
- Language direction, punctuation, and numerals are handled consistently.
- The final output includes source attribution and alt text.

## Edge cases and failure handling

- Conflicting source values: show the discrepancy or ask which source governs; do not silently select one.
- Missing source metadata: mark the item unresolved and request the missing source if essential.
- Too much content: propose multiple graphics or a short series rather than shrinking text excessively.
- Unclear chart denominator: do not plot until the denominator or measurement basis is clear.
- Image model distorts text: separate text from image generation and place exact text in an editable design layer.
- Mixed RTL/LTR: specify direction per text block and inspect punctuation, numerals, and inline identifiers.

## Example

Input: a 20-page public report about household energy use. Output: a one-page comparison infographic with a source ledger, clearly labelled units, a readable chart, and an explicit note about the report's geographic and time coverage.


Before running a helper, confirm its inputs and write scope. Limit reports and diffs to data appropriate for the intended audience.

## Supporting resources

- [Workflow playbook](references/workflow-playbook.md) for a more detailed walkthrough or a handoff.
- [Quality gates](references/quality-gates.md) when reviewing a final deliverable.
- [Intake template](templates/intake.md) when several inputs or constraints need tracking.
- [Deliverable template](templates/deliverable.md) when a reusable handoff is needed.
- [Evaluation cases](evals/test-cases.md)

Read supporting resources only when they are relevant to the current task. Keep the main workflow focused and use the templates as starting points, not mandatory forms.

## Persian and mixed-language artifact handoff

When creating or editing Persian content, apply the multilingual-document-formatter-qa Persian profile and the relevant format profile before delivery. Confirm Persian paragraphs are RTL; prefer justified prose, otherwise right-aligned, with right/center headings. Check contextual Persian punctuation, ordinary neutral characters' proofing language where supported, ZWNJ, appropriate fonts, mixed-script order, and suitable horizontally/vertically centered table cells. Preserve foreign-language content, formulas, links and identifiers. Reopen and render the actual artifact; distinguish verified properties from unsupported or unchecked ones.
