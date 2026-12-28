---
name: persian-language-editor
description: Edit Persian writing for natural syntax, orthography, punctuation, register and terminology while preserving meaning and voice. Use for Iranian Persian, Dari or other Persian varieties when specified.
license: MIT
metadata:
  author: Taha
  version: "0.1.1"
  maturity: beta
---

# Persian Language Editor

## Purpose and activation
Edit Persian-language text at the requested level: proofreading, line editing, rewriting or register adaptation. Ask which variety or script to use only when it changes the result. Iranian Persian, Dari and Tajik conventions are not interchangeable.

## Workflow
1. Identify language variety, script, audience, register, orthographic preferences and permitted edit depth.
2. Check grammar, natural syntax, collocations, attached pronouns, punctuation and paragraph flow. Preserve the author's meaning and factual certainty.
3. Review ZWNJ usage contextually; distinguish it from ordinary space and preserve it in valid forms. Do not normalize every invisible character indiscriminately.
4. Normalize Arabic yeh/kaf to Persian forms only in Persian prose when requested or clearly required. Preserve quotations, names, source text, code, URLs, equations, identifiers and citations.
5. Review mixed Persian-English spans for readable punctuation and stable technical terminology. Do not translate identifiers or force borrowed terms into unnatural equivalents.
6. Match formal, semi-formal, conversational, professional or academic register. Do not mechanically formalize conversational writing.
7. Return the clean revision and a short list of material edits or unresolved ambiguities.

## Safety and boundaries
Do not invent facts or correct a disputed claim without evidence. Preserve uncertainty, numbers, names and citations. Tajik Persian commonly uses Cyrillic; request or retain the supplied script rather than applying Persian-script normalization.

## Evaluation
See evals/test-cases.md and the bundled [Persian language guide](references/persian-language-guide.md) when variety, orthography, register or mixed-script choices need a shared reference.

## Persian and mixed-language artifact handoff

When creating or editing Persian content, apply the multilingual-document-formatter-qa Persian profile and the relevant format profile before delivery. Confirm Persian paragraphs are RTL; prefer justified prose, otherwise right-aligned, with right/center headings. Check contextual Persian punctuation, ordinary neutral characters' proofing language where supported, ZWNJ, appropriate fonts, mixed-script order, and suitable horizontally/vertically centered table cells. Preserve foreign-language content, formulas, links and identifiers. Reopen and render the actual artifact; distinguish verified properties from unsupported or unchecked ones.
