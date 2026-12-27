---
name: ai-model-workflow-benchmark-selector
description: "Use to choose or benchmark candidate AI models and runtimes on a representative workload; use troubleshooting for an observed regression."
license: MIT
metadata:
  author: Taha
  version: "0.2.5"
  maturity: beta
---

# AI Model & Workflow Benchmark Selector

## Start here

Pick representative tasks and predeclare the quality floor before ranking on cost or speed. Mark candidates that breach a hard constraint as ineligible. Report unmeasured metrics separately from measured results.

## Mission

Select AI models based on measured performance on the intended workload and deployment environment rather than popularity, parameter count, or isolated benchmark claims.

## When to use this skill

- The user wants to compare or select AI models for one or more tasks.
- The user needs to determine whether models fit a hardware or runtime constraint.
- The user wants a reproducible benchmark suite or model evaluation report.

## When not to use this skill

- The user asks for a universal model ranking without specifying tasks or constraints.
- The available evidence is only marketing claims or unverified benchmark summaries; label it accordingly.
- The task involves safety-critical deployment and no domain-specific validation or governance process is available.

## Required inputs

- Target tasks and representative inputs.
- Candidate model names, versions, quantizations, and providers.
- Hardware, runtime, memory, context, network, and privacy constraints.
- Latency, quality, cost, throughput, and licensing priorities.
- Evaluation data and any domain-specific acceptance thresholds.

If an essential input is missing and it materially changes the result, ask one focused question. Otherwise proceed with a clearly stated assumption. Reuse information already supplied. Assumptions are limited to reversible analysis; obtain explicit user approval for destructive changes, external disclosure of private data, or other consequential actions.

## Scope and related skills

For model selection coupled with runtime or quality fault diagnosis, route to `ai-model-evaluation-troubleshooter` when that package is available.

## Workflow

### 1. Define the workload
Break the use case into concrete tasks, input types, output requirements, context lengths, and failure costs. Do not benchmark a model on generic questions if the real task is specialized.

### 2. Capture deployment constraints
Record hardware, memory, runtime, quantization, context window, concurrency, network access, data residency, and budget. Distinguish advertised capability from what the chosen runtime supports.

### 3. Verify candidate identity
Record exact model version, provider, checkpoint, quantization, inference engine, settings, and date. Check model cards and licenses from authoritative sources.

### 4. Design representative tests
Create a balanced test set covering routine, difficult, ambiguous, long-context, edge, and adversarial cases. Use identical prompts and conditions where comparison is intended.

### 5. Define scoring before testing
Choose task-specific metrics: correctness, completeness, groundedness, instruction adherence, latency, throughput, memory, cost, and failure rate. Set weights and acceptance thresholds before seeing results.

### 6. Control test conditions
Fix relevant settings, record seeds where applicable, repeat stochastic tests, and separate warm-up from measured runs. Avoid comparing different context lengths or hardware conditions as if they were equivalent.

### 7. Evaluate output quality
Use explicit rubrics and, for important decisions, human review. Blind model identities where practical. Score factual errors and unsafe behavior separately from style.

### 8. Measure operational performance
Measure time to first token, total latency, tokens per second where meaningful, peak memory, failures, retries, and resource contention. Record measurement method and variability.

### 9. Analyze trade-offs
Compare quality against resource use and cost. Identify task-specific winners, unacceptable failure modes, and cases where a smaller or cheaper model is sufficient.

### 10. Produce a reproducible recommendation
Provide the benchmark set, exact configurations, raw results, scoring method, limitations, model license notes, and recommendation by workload. State when more testing is required.


## Expected deliverables

- A workload and constraint matrix.
- A candidate model inventory.
- A reproducible test suite and scoring rubric.
- Raw benchmark results.
- A task-by-task comparison.
- A deployment recommendation with caveats.
- A repeatable benchmark report and retest plan.

## Practical decision rules

Freeze a task-specific evaluation set, record provenance and contamination risks, hold prompts/configuration and environment constant, repeat nondeterministic runs, report dispersion and failure categories. Separate same-hardware results from cross-hardware measurements; do not normalize performance without justified methodology. Verify model identity, pricing and license from current first-party documentation.

## Quality gates

A deliverable is not complete until the relevant checks below have been addressed:

- Exact model and runtime versions are recorded.
- Test prompts are representative and identical where appropriate.
- Scoring criteria are defined before results are reviewed.
- Quality and performance are measured separately.
- Stochastic results are repeated where feasible.
- Hardware and runtime constraints are included.
- Licensing and data-handling constraints are checked.
- No single aggregate score hides critical failure modes.

## Edge cases and failure handling

- Model updated mid-test: freeze version or restart the comparison.
- Different quantizations: report as different deployment candidates.
- Hosted API variability: record date, region if relevant, model identifier, and settings.
- Small evaluation set: label results exploratory and avoid strong rankings.
- Benchmark contamination: avoid using public benchmark answers as the only test set.
- Hardware throttling: record thermal/power conditions and repeat anomalous runs.
- Sensitive prompts: use synthetic or approved test data.

## Example

Input: three candidate models and a laptop with limited memory. Output: a task-specific evaluation set, measured latency and memory, a quality rubric, and separate recommendations for writing, coding, and visual extraction.

## Supporting resources

- [Workflow playbook](references/workflow-playbook.md) for a more detailed walkthrough or a handoff.
- [Quality gates](references/quality-gates.md) when reviewing a final deliverable.
- [Intake template](templates/intake.md) when several inputs or constraints need tracking.
- [Deliverable template](templates/deliverable.md) when a reusable handoff is needed.
- [Evaluation cases](evals/test-cases.md)

Read supporting resources only when they are relevant to the current task. Keep the main workflow focused and use the templates as starting points, not mandatory forms.

Use the [provider verification record](references/provider-verification.md) for current model, cost, license and capability checks.

## Reproducible evaluation contract

Before scoring candidates, define the user objective as a construct and assess whether each metric measures it directly or acts only as a proxy. State the expected relationship and known blind spots. For example, image similarity cannot establish identity preservation; a language-model preference score cannot by itself prove factual correctness.

Record:
- Baseline, positive control and negative control, plus why each is suitable.
- Fixed workload, data provenance, sample selection and contamination risks.
- Hard eligibility constraints for license, privacy, cost, hardware, memory, runtime and quality floor.
- Task-level metrics, rubric, thresholds and weights chosen before observing candidate results.
- Exact candidate identity, version, quantization, provider, configuration, environment and run date.
- Repeats, uncertainty, missing observations and human-review method.

Apply hard constraints before any weighted score. Do not let an aggregate score compensate for a critical failure. Do not compare scores from incompatible task sets or methodologies as if they were equivalent. Separate measured results, provider claims, estimates and unknowns in the report.
