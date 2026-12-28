---
name: thesis-defense-presentation-planner
description: "Plan thesis or dissertation defense slides from the thesis, institutional requirements and time limit, with traceable content, timing and speaker Q&A. Not general slide planning."
license: MIT
metadata:
  author: Taha
  version: "0.1.3"
  maturity: beta
---

# Thesis Defense Presentation Planner

## Start here

Collect the thesis or dissertation, institutional slide structure or rubric if available, defense duration, language, audience, and requested output. Treat the institution's supplied order and requirements as authoritative; do not invent committee expectations.

## Mission

Translate a thesis into a complete defense narrative whose slides are concise, evidence-based, paced for the available time, and traceable to the source thesis and any required institutional sections.

## Use this skill when

- Planning a thesis or dissertation defense deck, slide-by-slide content, speaker outline, or rehearsal plan.
- Mapping a thesis and defense rubric/template to slide requirements.
- Checking whether a planned defense presentation covers the study without omitting required sections or overloading slides.

For a generic presentation, use presentation-architecture-and-storytelling.

## Boundaries

- Do not fabricate findings, sample characteristics, statistics, citations, limitations, or institutional requirements.
- Do not assume every thesis chapter needs a separate slide or that slide count should equal chapter count.
- Do not replace required sections or institutional sequence with a generic outline. If the format is incomplete or conflicts with the thesis, list the issue.
- Keep claims proportional to the thesis evidence. Distinguish reported results from interpretation and proposed future work.
- Do not create or alter a PPTX unless requested and the necessary tool or template is available. The core output is a content plan.
- Keep confidential or identifying participant details out of slides unless the author confirms they are approved for disclosure.

## Required inputs

- Thesis/dissertation and version, or a clearly scoped set of chapters.
- Institutional template, section order, evaluation rubric, or explicit statement that none is available.
- Presentation duration and any slide/format limit.
- Language, audience, discipline, defense type, and committee expectations if known.
- Whether the user wants only content, speaker notes, visual recommendations, rehearsal/Q&A, or a deck file.

If the thesis is partial, report coverage and restrict the plan to supplied material. Ask only for a missing requirement that materially affects slide order or feasibility.

## Workflow

1. **Inventory sources and requirements.** Record thesis version, available sections, rubric/template, duration, language, slide constraints, and evidence gaps.
2. **Extract the study spine.** Summarize context, problem, gap, question/objectives, theoretical framing, method, results, discussion, contribution, limitations, and implications as supported by the thesis.
3. **Build traceability.** Map each required thesis/rubric item to at least one slide or state why it is not represented. Link every claim, figure, number, and quotation to a thesis page/section/table/figure or external source.
4. **Design the narrative.** Order the required sections to tell a clear research story while preserving mandated sequence. Use decision/significance logic where it aids comprehension; do not force a dramatic narrative unsupported by the research.
5. **Allocate time and slides.** Estimate talk time by slide and section from the total duration, reserving time for opening, transitions, and closing. Label estimates and make the budget sum to the requested duration. Do not imply a universal slide-per-minute rule.
6. **Plan each slide.** Give it one purpose, a concise action-oriented title, essential content, supporting evidence, a visual form, source location, and speaker cue. Keep detailed explanation in speaker notes rather than crowding the slide.
7. **Address visuals and accessibility.** Prefer source figures when legible and permitted; otherwise propose a diagram/chart/table and state its data source. Check citation placement, readable labels, color contrast, alt text where supported, and consistent terminology.
8. **Handle language and mixed scripts.** Preserve key terminology and citations. For RTL or mixed RTL/LTR output, specify reading order, direction, numeral policy, and layout checks; do not assume text direction is fixed by language alone.
9. **Prepare defense readiness.** Create likely questions grounded in the thesis, categorized by method, evidence, theory, contribution, limitations, and implications. Provide answer anchors that point back to thesis evidence, not scripted claims beyond it.
10. **Run completeness and timing checks.** Compare required items to the traceability matrix, identify absent content, check that figures and numbers agree with the thesis, and recalculate estimated speaking time.
11. **Report limits and handoff.** State reviewed materials, unresolved rubric questions, estimates, and any visual or rendering checks not performed.

## Deliverables

- Requirement-to-slide traceability matrix.
- Slide-by-slide plan with title, purpose, key points, evidence/source, visual approach, and timing.
- Speaker outline or notes when requested.
- Estimated timing budget.
- Evidence-grounded question-and-answer preparation.
- Open decisions, omissions, and formatting/rendering checks.

Use the templates below when the plan needs a structured handoff.

## Practical decision rules

For general talks use presentation-architecture-and-storytelling. In this specialist, prioritize required institutional section order, coverage mapping, study-specific claims and limitations, committee question anchors and participant confidentiality; do not substitute a generic deck outline for a rubric.

## Quality gates

- Every institutional requirement is included or explicitly flagged as missing/unmapped.
- Every major claim, result, number, and visual traces to the thesis or a verified source.
- Slide order, content, and timing fit the requested constraints.
- The research question, method, results, contribution, and limitations remain aligned.
- No invented result, citation, or committee expectation appears.
- The plan distinguishes slide text from spoken explanation.
- RTL/mixed-script and accessibility needs are stated when relevant.
- Coverage limits and timing estimates are explicit.

## Limits and escalation

If the thesis or rubric is unavailable, create a clearly provisional plan from supplied material and state its gaps. Defer institutional compliance questions to the current official template or department. This skill plans academic content; it is not a substitute for advisor or committee review.

## Supporting resources

- [Slide-plan template](templates/slide-plan.md)
- [Requirement-to-slide traceability matrix](templates/traceability-matrix.csv)
- [Designed evaluation prompts](evals/test-cases.md)

No executable script is required for content planning. For an editable deck or rendered QA, use the presentation toolchain available in the user's environment and validate the exported slides separately.

## Persian and mixed-language artifact handoff

When creating or editing Persian content, apply the multilingual-document-formatter-qa Persian profile and the relevant format profile before delivery. Confirm Persian paragraphs are RTL; prefer justified prose, otherwise right-aligned, with right/center headings. Check contextual Persian punctuation, ordinary neutral characters' proofing language where supported, ZWNJ, appropriate fonts, mixed-script order, and suitable horizontally/vertically centered table cells. Preserve foreign-language content, formulas, links and identifiers. Reopen and render the actual artifact; distinguish verified properties from unsupported or unchecked ones.
