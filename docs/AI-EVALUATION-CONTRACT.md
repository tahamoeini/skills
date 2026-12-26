# AI model and workflow evaluation contract

Use the same contract for model selection and model troubleshooting. Freeze the objective and scoring rules before comparing candidates.

## Objective and validity
Define the real task and error cost. Identify the construct being measured, whether a metric is direct or proxy, expected relationship to the objective, and failure cases it cannot detect. Do not use an attractive proxy as a substitute for the user outcome.

## Controls and constraints
Record the baseline, positive control, negative control, rationale, hard constraints and minimum quality floor. Apply license, privacy, cost, hardware, memory, context, runtime and quality constraints before aggregate scoring.

## Dataset and protocol
Record source, permission, version, sampling, exclusions, preprocessing, split, leakage and public benchmark contamination risks. Use representative routine, difficult, ambiguous, long-context and adversarial cases. Hold prompt, model settings and environment constant where comparability is claimed.

## Measurement and analysis
Predefine task metrics, human rubric, weights, thresholds and stop rules. Capture raw per-case outcomes, failures, latency, throughput, memory and cost separately. Repeat stochastic trials; report sample size, dispersion, missingness and uncertainty. Use blinded human review when the objective is not machine-observable.

## Reporting
Identify provider/model/checkpoint/version, quantization, runtime, hardware, configuration and date. Separate observed results from marketing claims, estimates and unknowns. Compare only methods that measure sufficiently similar tasks. No weighted score overrides a hard constraint or hides a critical failure.

## Troubleshooting extension
Reproduce known-good and failing runs, check data labels/preprocessing/metrics first, then isolate one variable per experiment. State evidence for and against each root-cause hypothesis. If the cause is not isolated, report it as unresolved.
