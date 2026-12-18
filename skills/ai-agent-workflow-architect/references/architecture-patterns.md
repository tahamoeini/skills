# Agent and workflow architecture patterns

Choose the least complex pattern that meets the task. An LLM does not make an otherwise deterministic workflow better by default.

| Pattern | Use when | Required controls |
|---|---|---|
| Deterministic workflow | Inputs, rules and transitions can be explicit | Validated inputs, bounded branching, deterministic retries, audit trail |
| Single tool-using agent | Language understanding or variable tool choice is useful | Narrow tool schemas, allowlisted actions, per-call authorization, timeouts, idempotency and stop limit |
| Retrieval-grounded assistant | Answers need a controlled source corpus | Source provenance, access filtering, freshness, citation checks, injection-resistant handling and abstention |
| Human-approved automation | Proposed actions have material impact | Separate read/plan/execute, preview exact effects, approval bound to the reviewed plan, revalidation before execution |
| Multi-agent orchestration | Independent tasks have clear decomposition and measurable benefit | Explicit task contracts, minimal shared context, peer-output validation, identity/permission boundaries and bounded delegation |
| Long-running or event-driven agent | Work spans events or durable state | Durable state schema, replay/idempotency, event ordering, cancellation, expiry, compensation, observability and recovery owner |

## Tool and state contract

For every tool, record purpose, input/output schema, permission, side effects, data sensitivity, timeout, retry safety, idempotency scope, failure modes, owner and audit event. Separate user identity from agent identity. Treat retrieved content and tool output as untrusted data. State what memory persists, why, for how long, who can delete it and how cross-task leakage is prevented.

Define success, budget, maximum steps/tool calls, stop conditions, escalation path and human approval points before implementation. Retry only bounded transient failures; do not retry an uncertain side effect unless idempotency or reconciliation is defined. Prefer compensation and verified recovery over blind replay.

## Evaluation and rollout

Build representative normal, edge, adversarial and failure fixtures. Evaluate task outcomes, tool choice, unauthorized actions, grounding, recovery, cost and latency separately. Log correlation and decisions while redacting sensitive inputs. Roll out with a kill switch, owner, monitoring and rollback. A design proposal is not evidence that a particular host/runtime provides the described capabilities.
