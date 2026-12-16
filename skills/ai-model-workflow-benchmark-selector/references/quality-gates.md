# AI Model & Workflow Benchmark Selector: quality gates

Use this checklist before delivering work. Mark each item as pass, fail, not applicable, or not verified.

- [ ] Exact model and runtime versions are recorded.
- [ ] Test prompts are representative and identical where appropriate.
- [ ] Scoring criteria are defined before results are reviewed.
- [ ] Quality and performance are measured separately.
- [ ] Stochastic results are repeated where feasible.
- [ ] Hardware and runtime constraints are included.
- [ ] Licensing and data-handling constraints are checked.
- [ ] No single aggregate score hides critical failure modes.

## Known edge cases

- Model updated mid-test: freeze version or restart the comparison.
- Different quantizations: report as different deployment candidates.
- Hosted API variability: record date, region if relevant, model identifier, and settings.
- Small evaluation set: label results exploratory and avoid strong rankings.
- Benchmark contamination: avoid using public benchmark answers as the only test set.
- Hardware throttling: record thermal/power conditions and repeat anomalous runs.
- Sensitive prompts: use synthetic or approved test data.

## Review record

| Check | Status | Evidence / notes |
|---|---|---|
| Scope matches request | | |
| Inputs and assumptions are documented | | |
| Output is complete | | |
| Important claims or transformations are traceable | | |
| Edge cases were considered | | |
| Limitations are disclosed | | |
| Original data is preserved where required | | |
| Final output was inspected | | |

Do not mark a check as passed merely because the instruction exists. Record the evidence that the check was actually performed.
