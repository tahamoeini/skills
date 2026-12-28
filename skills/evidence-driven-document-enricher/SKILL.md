---
name: evidence-driven-document-enricher
description: "Fill specific evidence gaps in an existing document, integrating verified findings while preserving scope; use the integrated research workflow for end-to-end revision."
license: MIT
metadata:
  author: Taha
  version: "0.2.5"
  maturity: beta
---

# Evidence-Driven Document Enricher

## Start here

Create one gap-to-claim record for each proposed addition. If the task also requires a reproducible broad search and bibliography reconciliation, choose `research-to-document-enricher` when available.

## Mission

Improve an existing document by adding relevant, verifiable evidence exactly where it strengthens the argument, without padding or replacing the author's intent.

## When to use this skill

- The user wants to expand an existing document with more evidence or references.
- The document contains claims that need stronger support or sections that need deeper coverage.
- The user wants research integrated into existing sections rather than delivered as a disconnected literature review.

## When not to use this skill

- The user wants a new document from scratch rather than enrichment.
- The source text is unavailable or too incomplete to identify its argument.
- The user asks for empirical findings without data; simulations must be explicitly labelled and must not be presented as observations.

## Required inputs

- Existing document and any prior versions.
- Subject, audience, intended publication standard, and scope.
- Source requirements: date range, language, peer-reviewed or official sources, geographic scope.
- Preservation rules and whether new sections may be added.

If an essential input is missing and it materially changes the result, ask one focused question. Otherwise proceed with a clearly stated assumption. Reuse information already supplied. Assumptions are limited to reversible analysis; obtain explicit user approval for destructive changes, external disclosure of private data, or other consequential actions.

## Persian-first editable output

If the deliverable is an editable Persian DOCX/Google Docs, follow [the Persian document acceptance contract](../../docs/PERSIAN-DOCUMENT-ACCEPTANCE.md). Persian paragraphs must be RTL; body justified by default (right/center for suitable short text), never left-aligned. Inspect Word punctuation/space proofing language separately from visual direction, without corrupting citations or Arabic quotes. Do not claim document QA for plain-text inserts.

## Scope and related skills

For a full discovery-to-revision lifecycle, route to `research-to-document-enricher`. For source discovery or appraisal as a distinct task, route to `research-resource-discovery` or `evidence-synthesis-and-appraisal` when those packages are available.

## Workflow

### 1. Establish the baseline
Read the document and map its purpose, thesis, section structure, terminology, claims, and existing evidence. Do not begin searching before understanding what the document already says.

### 2. Identify evidence gaps
Classify gaps as unsupported claims, outdated evidence, missing counterarguments, unclear definitions, absent context, weak comparisons, or unresolved uncertainty. Avoid treating every paragraph as needing more citations.

### 3. Prioritize gaps
Rank gaps by importance to the central argument, likely reader questions, risk of factual error, and availability of credible evidence.

### 4. Write targeted research questions
Create specific, answerable questions tied to document locations. Include scope, time period, population, geography, and the type of evidence needed.

### 5. Search and screen sources
Search authoritative and scholarly sources appropriate to the topic. Record search terms, inclusion criteria, source type, publication date, and relevance. Distinguish primary research, reviews, policy documents, and commentary.

### 6. Extract evidence accurately
Record the finding, method, sample or scope, limitations, and exact source location. Do not infer causality from correlation or generalize beyond the study population.

### 7. Synthesize, including disagreement
Compare sources, identify convergence and conflict, and state what remains uncertain. Do not cherry-pick only evidence supporting the existing thesis.

### 8. Plan integration
Map each finding to a specific paragraph or section. Decide whether it supports, qualifies, challenges, or contextualizes the existing argument. Avoid citation dumping.

### 9. Integrate with minimal disruption
Add or revise content in the author's voice and structure where possible. Preserve the original position unless the evidence requires a clearly explained correction. Maintain citation traceability.

### 10. Re-audit the document
Check coherence, redundancy, claim support, citations, reference list, terminology, and transitions. Produce a change log and list evidence gaps that remain unresolved.


## Expected deliverables

- An evidence-gap map.
- A set of targeted research questions.
- A source-screening and evidence matrix.
- An enriched document or insertion-ready passages.
- Updated citations and references where verified.
- A change log showing where evidence was integrated.
- A remaining-gaps and limitations report.

## Practical decision rules

Locate each gap, identify the evidence needed and acceptable source types, log candidates screened and excluded, and connect every proposed insertion to an evidence location. Keep original text when evidence is weak or contrary until a qualified alternative is agreed.

## Quality gates

A deliverable is not complete until the relevant checks below have been addressed:

- Every added factual claim is linked to a source.
- The source supports the precise claim being made.
- Study methods, scope, and limitations are not overstated.
- Conflicting evidence is represented fairly.
- New material strengthens the document's purpose rather than adding volume alone.
- The original argument and authorial intent are preserved unless a change is justified.
- Citations and references are reconciled after integration.
- Unresolved questions remain explicit.

## Edge cases and failure handling

- Evidence is mixed: present the disagreement and explain possible reasons rather than forcing consensus.
- Only abstracts are accessible: distinguish abstract-level extraction from full-text review.
- Source is old but foundational: retain when relevant and explain its role alongside newer evidence.
- No suitable source exists: report the gap; do not fill it with speculation.
- Document claim is false: flag it and propose a correction with evidence rather than quietly rewriting the argument.
- User asks for synthetic data: label all generated values as simulated and keep them separate from empirical findings.

## Example

Input: a chapter with several unsupported claims about a public policy. Output: an evidence-gap map, targeted search questions, a source matrix, integrated passages with citations, and a list of claims that remain unresolved.

## Supporting resources

- [Workflow playbook](references/workflow-playbook.md) for a more detailed walkthrough or a handoff.
- [Quality gates](references/quality-gates.md) when reviewing a final deliverable.
- [Intake template](templates/intake.md) when several inputs or constraints need tracking.
- [Deliverable template](templates/deliverable.md) when a reusable handoff is needed.
- [Evaluation cases](evals/test-cases.md)

Read supporting resources only when they are relevant to the current task. Keep the main workflow focused and use the templates as starting points, not mandatory forms.

## Persian and mixed-language artifact handoff

When creating or editing Persian content, apply the multilingual-document-formatter-qa Persian profile and the relevant format profile before delivery. Confirm Persian paragraphs are RTL; prefer justified prose, otherwise right-aligned, with right/center headings. Check contextual Persian punctuation, ordinary neutral characters' proofing language where supported, ZWNJ, appropriate fonts, mixed-script order, and suitable horizontally/vertically centered table cells. Preserve foreign-language content, formulas, links and identifiers. Reopen and render the actual artifact; distinguish verified properties from unsupported or unchecked ones.
