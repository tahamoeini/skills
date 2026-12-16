# Complex Workflow Mapper: quality gates

Use this checklist before delivering work. Mark each item as pass, fail, not applicable, or not verified.

- [ ] Start and end boundaries are explicit.
- [ ] Every decision branch has a condition and outcome.
- [ ] Every important failure has a defined response or open issue.
- [ ] Actors and systems are not conflated.
- [ ] Data handoffs and state changes are traceable.
- [ ] Diagram syntax renders or is clearly labelled as a draft.
- [ ] The diagram matches the written workflow.
- [ ] Assumptions are visibly separated from confirmed facts.

## Known edge cases

- Unclear ownership: mark the owner as TBD instead of assigning responsibility by guess.
- Concurrent steps: model parallelism explicitly rather than forcing a linear sequence.
- Retries: specify retry condition, limit, backoff, and duplicate protection only when known; otherwise list them as design decisions.
- Long process: split into subprocesses and provide a top-level overview.
- Conflicting descriptions: show both variants and ask which is authoritative.
- No exception information: propose likely failure questions, but label them as analysis prompts rather than confirmed behavior.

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
