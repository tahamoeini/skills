# Evidence-Driven Technical Troubleshooter: quality gates

Use this checklist before delivering work. Mark each item as pass, fail, not applicable, or not verified.

- [ ] The exact error is preserved rather than paraphrased.
- [ ] Facts, hypotheses, and conclusions are separated.
- [ ] Tests are designed to distinguish causes.
- [ ] Only one material variable changes per test where feasible.
- [ ] Destructive commands are not recommended casually.
- [ ] Secrets and sensitive data are redacted.
- [ ] The proposed fix is verified and regression-tested.
- [ ] Uncertainty and residual risk are explicit.

## Known edge cases

- Intermittent issue: collect timestamps, environment differences, and logs before changing configuration.
- No reproduction: document conditions and increase observability rather than claiming a root cause.
- Multiple errors: identify the first causal failure, not just downstream symptoms.
- Dependency conflict: inspect versions and dependency graph before reinstalling.
- Production impact: prioritize containment, rollback, and escalation over experimentation.
- Security indicators: preserve evidence and follow incident-response procedures; do not erase logs or disable controls.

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
