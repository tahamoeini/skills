---
name: artifact-acceptance-auditor
description: Independently audit software, documents, presentations, data, research and other deliverables against explicit acceptance criteria. Use before sign-off or release when evidence matters.
license: MIT
metadata:
  author: Taha
  version: "0.1.1"
  maturity: beta
---

# Artifact Acceptance Auditor

## Purpose and activation
Make an evidence-based acceptance decision for a finished or candidate artifact. Choose the smallest suitable profile from this package's `profiles/` directory. Delegate specialized checks to the relevant skill and retain the evidence in one acceptance record.

## Required inputs
Artifact and revision, active requirement IDs, acceptance criteria, intended audience and use, risk level, available renderers or runtime, and permitted inspection scope. If the artifact or criteria are unavailable, return Blocked with the missing evidence.

## Workflow
1. Freeze the artifact identity: path or source, version or hash when available, date, and inspected scope.
2. Map every mandatory criterion to a method and expected evidence. Mark criteria as not applicable only with a reason.
3. Inspect structure, semantics, behavior, security, source provenance and visual output as relevant to the artifact profile.
4. Re-run relevant regression checks against the prior accepted baseline. Separate changed behavior from unchanged evidence.
5. Classify findings by severity, affected requirement, reproduction or location, confidence and owner.
6. Decide Pass, Pass with documented limitations, Fail, Blocked or Not applicable. A mandatory criterion without evidence cannot pass.
7. Record tools, versions, commands, observed results, exceptions and unverified areas in templates/acceptance-report.md.

## Evidence rules
A file existing proves existence only. A successful build proves the build command completed only. Structural inspection does not prove visual readability; a checksum proves byte identity against a trusted digest, not publisher authenticity. State the boundary of every method.

## Safety and limits
Do not modify the artifact during an independent audit unless the user requests remediation. Use approved synthetic or redacted data. Do not imply legal, accessibility, security or scientific certification from a checklist.

## Persian document gate

For Persian-first document artifacts, use [the repository Persian acceptance contract](../../docs/PERSIAN-DOCUMENT-ACCEPTANCE.md) alongside the artifact-specific profile. Explicit left-aligned Persian prose, wrong RTL direction or unverified required Word punctuation/space language checks must not be reported as a full Pass. Preserve justified body defaults and legitimate right/center exceptions. Track structural/OOXML proof separately from target-application inspection.

## Handoffs
Use software-requirements-specifier for requirement coverage, multilingual-document-formatter-qa for document rendering, presentation-architecture-and-storytelling for deck QA, reference-record-verifier for source identity, and ai-workflow-security-privacy-reviewer for workflow threats.

## Persian and mixed-language artifact handoff

When creating or editing Persian content, apply the multilingual-document-formatter-qa Persian profile and the relevant format profile before delivery. Confirm Persian paragraphs are RTL; prefer justified prose, otherwise right-aligned, with right/center headings. Check contextual Persian punctuation, ordinary neutral characters' proofing language where supported, ZWNJ, appropriate fonts, mixed-script order, and suitable horizontally/vertically centered table cells. Preserve foreign-language content, formulas, links and identifiers. Reopen and render the actual artifact; distinguish verified properties from unsupported or unchecked ones.
