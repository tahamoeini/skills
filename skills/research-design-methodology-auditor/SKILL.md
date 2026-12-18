---
name: research-design-methodology-auditor
description: "Audit a study, thesis or proposal for alignment of question, theory, constructs, methods, evidence, analysis and claims; not source discovery or synthesis."
license: MIT
metadata:
  author: Taha
  version: "0.1.2"
  maturity: beta
---

# Research Design and Methodology Auditor

## Start here

Identify the study type, discipline, research stage, and materials provided. Build an alignment chain from problem to claims. Review only what the supplied text or verified sources support; label missing evidence and unresolved design choices.

## Mission

Give researchers a concrete, evidence-aware audit of whether their research question, theoretical framing, design, data, analysis, and conclusions fit together, with prioritized repair options.

## Use this skill when

- Reviewing a proposal, thesis, dissertation, empirical paper, conceptual study, or mixed-methods plan for methodological coherence.
- Checking whether hypotheses, constructs, operationalization, sampling, data, analysis, and claims are aligned.
- Deciding whether a proposed method can answer a stated question or support a stated inference.

For source discovery, use research-resource-discovery. For synthesis and appraisal of a supplied source set, use evidence-synthesis-and-appraisal. This skill audits the design logic that connects the evidence to the research claim.

## Boundaries

- Do not declare a contribution novel without a scoped, documented comparison with relevant literature.
- Do not invent data, measures, sample properties, study results, citations, or methodological details.
- Do not treat a checklist as proof of validity, causal identification, rigor, or publication readiness.
- Do not impose quantitative methods, hypothesis testing, or a single philosophical paradigm on research questions that do not require them.
- Respect discipline, research tradition, institutional requirements, and ethics review; identify rather than silently resolve genuine paradigm differences.
- Label proposed repairs as alternatives, not facts about what the study did.

## Required inputs

Use whatever is provided: research problem, questions, objectives, theoretical framework, constructs, hypotheses/propositions, design, sampling, instrument or protocol, data, analysis plan/results, claims, references, and institutional/disciplinary criteria. If only a fragment is supplied, bound the audit to that fragment and state what cannot be judged.

## Workflow

1. **Set the audit scope.** Identify artifact, version, study type, discipline, stage, and criteria. Record unavailable sections that constrain the review.
2. **Reconstruct the study logic.** Summarize the problem, gap or motivation, research question, intended contribution, theoretical lens, and target inference in the authors' terms.
3. **Build the alignment chain.** Map: problem → question/objective → theory/concepts → constructs or analytic focus → design/data → analysis → result → claim/contribution.
4. **Check question-method fit.** Determine whether the design can answer the question. For quantitative work inspect estimands, variables, measurement, comparison, sampling, power/precision where relevant, and identification assumptions. For qualitative work inspect case/participant selection, data generation, analytic approach, reflexivity, and evidence-to-interpretation links. For mixed methods inspect rationale, sequence/priority, integration, and unresolved divergence. For conceptual/theoretical work inspect definitions, premises, inferential steps, boundary conditions, and counterarguments.
5. **Audit constructs and operationalization.** Check conceptual definition, observable indicators or coding, unit/level of analysis, measurement or coding rationale, reliability/credibility evidence where appropriate, and whether proxies support the intended claim.
6. **Review sampling and data.** Examine population/case selection, inclusion/exclusion, missingness, access, provenance, coverage, temporal and contextual fit, ethical permissions, privacy, and limits to transfer/generalization.
7. **Review analysis and inference.** Compare planned or reported analysis to questions and data; check assumptions and alternatives; distinguish description, association, prediction, mechanism, and causal inference. Flag overclaiming and unexamined rival explanations.
8. **Check theory and contribution.** Evaluate construct definitions, theoretical links, scope conditions, and contribution logic. Treat novelty as open unless a literature comparison is supplied or performed with traceable sources.
9. **Review transparency and integrity.** Check protocol/versioning, data and code availability where appropriate, deviations, conflicts, ethics, and reproducibility. Do not treat a checklist item as a universal mandate.
10. **Prioritize repair options.** Separate blocking validity issues from important improvements and editorial suggestions. For each issue cite a location, explain the consequence, propose one or more proportionate remedies, and state what trade-off or new evidence each remedy entails.
11. **Run a counter-reading.** Ask what a skeptical reader might conclude from the design as written and which alternative explanation or boundary condition would change the conclusion.
12. **Produce a bounded report.** State what was reviewed, what was not available, confidence, and follow-up evidence needed.

## Deliverables

- Concise study-logic summary.
- Alignment matrix with source locations.
- Prioritized findings with severity, evidence, consequence, and feasible repair options.
- Strengths and design choices that are defensible as written.
- Assumptions, limits, and open decisions.
- Optional revised question, hypothesis, method, or analysis plan only when requested; mark it as a proposal.

Use the templates below when a structured review handoff helps.

## Practical decision rules

Load [the study-type profile](references/study-profiles.md) when appropriate: quantitative, qualitative, mixed methods, conceptual and design science. Scrutinize estimands, selection, missingness, measurement validity, assumptions, competing explanations and design-specific inference limits.

## Quality gates

- Each finding points to an observed text location or a stated evidence gap.
- Study design is judged against the question, not a generic hierarchy of methods.
- The report distinguishes description, association, prediction, explanation, and causal claims.
- The methodology critique accounts for study type and disciplinary context.
- Recommendations explain their consequences and do not silently rewrite the research.
- The report states coverage limits and calibrates confidence.
- No citation or novelty claim is fabricated.

## Limits and escalation

Escalate ethical approval, regulated data handling, clinical or safety decisions, statistical analysis beyond available expertise or data, and discipline-specific standards to qualified reviewers. Recommend an independent methods review for high-stakes or disputed decisions.

## Supporting resources

- [Audit report template](templates/audit-report.md)
- [Research alignment matrix](templates/alignment-matrix.csv)
- [Designed evaluation prompts](evals/test-cases.md)

No executable code is required: the core job is interpretive review, and a table is sufficient for traceability. If the user supplies data and requests computation, use a separately appropriate statistical workflow and verify its tools.
