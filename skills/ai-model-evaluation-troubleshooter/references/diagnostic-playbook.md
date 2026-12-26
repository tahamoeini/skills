# AI evaluation diagnostics playbook

Use the same predeclared evaluation contract as the benchmark selector. A metric name alone does not establish validity.

## Failure isolation
Record a known-good and failing run using exact model/provider/version, weights or quantization, runtime, system libraries, data revision, preprocessing, prompt, decoding, seed and hardware. Identify every changed factor. If there is no known-good comparison, label the initial baseline provisional.

## Measurement checks
- Validate source data, labels, exclusions, splits, missingness, duplicates and contamination.
- Independently check metric implementation on synthetic positive and negative controls.
- Inspect per-case errors and aggregation; do not rely on a mean that hides a critical subgroup.
- Compare proxy results with the task objective and blinded human judgments where needed.
- Repeat stochastic runs and report sample size, dispersion and uncertainty.
- Check resource, latency and failure counters separately from output quality.

## Result record
For each hypothesis, state evidence for and against, experiment, observed result and confidence. Distinguish confirmed cause, contributing factor, correlation and unresolved possibility. Do not claim causal identification when more than one variable changed.
