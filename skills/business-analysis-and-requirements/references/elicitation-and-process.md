# Elicitation, process and requirement traceability

## Requirement layers

| Layer | Question | Example evidence |
|---|---|---|
| Business | What outcome or constraint must be satisfied? | Approved objective, policy or accountable owner |
| Stakeholder | What does each affected group need? | Interview, observation, support data, accessibility review |
| Solution | What behavior or quality must the solution provide? | Testable requirement tied to stakeholder need |
| Transition | What enables safe movement to the future state? | Migration, training, cutover, reconciliation, rollback |

Do not treat these layers as interchangeable. Proposed solution behavior does not prove a business need.

## Elicitation plan

List stakeholder roles and decision authority; identify missing or conflicting perspectives; choose an appropriate interview, workshop, observation, document review or data analysis; prepare neutral prompts; record consent and evidence provenance; and validate interpretations with participants. Label indirect reports and sampling limitations. Do not infer consensus from attendance.

## Process and rules

Describe trigger, actor, inputs, decisions, state changes, handoffs, outputs, exceptions and end states. Use a simple flow or swimlane when it communicates responsibility; use BPMN only when its notation adds needed precision and users can review it. Record business rules as condition/action or a decision table when combinations matter. Include boundary conditions, precedence and default behavior. Mark unresolved policy instead of making it up.

## Requirements quality and change

Use stable IDs and state actor, preconditions, behavior, result, failure/exception behavior, source, priority, owner and acceptance evidence. Trace objective → need → rule/requirement → test/acceptance → release evidence. Check duplicates, conflicts, ambiguity, feasibility and testability. For changes, identify affected processes, data, controls, integrations, roles, training, reporting and previously accepted tests. Record version, decision owner and approval status.

## Business acceptance and readiness

Derive acceptance scenarios from agreed rules and realistic exception paths. Name the business tester, evidence, environment and sign-off decision. Readiness may include policy updates, communications, training, support ownership, reconciliation, access, operational runbooks and rollback. Separate a proposed readiness item from evidence that it is complete.
