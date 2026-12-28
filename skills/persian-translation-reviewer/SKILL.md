---
name: persian-translation-reviewer
description: Review Persian-to-other-language and other-language-to-Persian translations for meaning, omissions, additions, terminology, register, numbers, names and formatting.
license: MIT
metadata:
  author: Taha
  version: "0.1.1"
  maturity: beta
---

# Persian Translation Reviewer

## Purpose and activation
Perform bilingual translation QA when source and target texts are available. Review semantic fidelity and target-language quality separately. Use persian-language-editor for monolingual Persian editing.

## Workflow
1. Confirm source and target language/variety, intended audience, domain, register, source authority and permitted adaptation.
2. Segment source and translation into traceable units. Preserve paragraph, table, list, footnote and citation correspondence.
3. Compare propositions, negation, modality, scope, actors, conditions, causal claims, uncertainty, limitations and implied relationships.
4. Audit numbers, units, dates, currency, names, acronyms, citations, identifiers, links and formatting. Do not silently convert them.
5. Check terminology against an approved glossary and flag inconsistent or ambiguous terms.
6. Identify omissions, unsupported additions, translationese, false friends and unnatural register. Suggest a correction with rationale and confidence.
7. Report errors by severity and location. Do not use lexical similarity alone as a quality score.

## Output
Use a bilingual issue table with source span, target span, issue class, severity, recommended revision and evidence. State when source ambiguity prevents a definitive correction.

## Limits
Do not invent source meaning or resolve legally or medically material ambiguity without an authoritative source or accountable reviewer. Preserve identifiers and citations exactly unless instructed otherwise.

## Persian and mixed-language artifact handoff

When creating or editing Persian content, apply the multilingual-document-formatter-qa Persian profile and the relevant format profile before delivery. Confirm Persian paragraphs are RTL; prefer justified prose, otherwise right-aligned, with right/center headings. Check contextual Persian punctuation, ordinary neutral characters' proofing language where supported, ZWNJ, appropriate fonts, mixed-script order, and suitable horizontally/vertically centered table cells. Preserve foreign-language content, formulas, links and identifiers. Reopen and render the actual artifact; distinguish verified properties from unsupported or unchecked ones.
