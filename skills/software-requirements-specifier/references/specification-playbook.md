# Engineering-ready behavioral specification

A specification states required behavior and constraints. An architecture proposes a way to implement them. Label proposed architecture and unverified current-state details explicitly.

## System boundary

Name actors, external systems, trust boundaries, inputs/outputs, source of truth and responsibilities. A context diagram is optional; do not invent components or deployed interfaces. Identify data classification, retention and authorization requirements.

## Behavior and invariants

Represent lifecycle behavior with a state/transition table when state matters: current state, trigger, preconditions, next state, side effects, duplicate handling, timeout and recovery. Define invariants that must hold across retries, concurrency and partial failure. Specify idempotency keys and their scope/retention only when needed; distinguish request acceptance from downstream completion.

## Interfaces and quality requirements

For each interface, capture semantics, schema/version, optionality, nullability, error taxonomy, authentication/authorization, timeout, retry, ordering, delivery/consistency guarantees and compatibility requirements. Treat unspecified guarantees as open decisions. Define measurable latency/throughput/availability targets only from an accountable source.

Operational requirements include observability, correlation, audit events, alerts, support ownership, reconciliation, data migration, backward compatibility, deployment gates and rollback. Avoid prescriptions where the business requirement is sufficient.

## Traceability and validation

For each requirement ID, record source/status, required behavior, normal and exception cases, security/privacy checks, acceptance test and evidence owner. Cover duplicate, concurrent, permission-denied, timeout, partial outcome and recovery paths where applicable. A requirement without an observable acceptance method is not ready for handoff.
