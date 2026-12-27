---
name: complex-workflow-mapper
description: "Map business, service, organizational, data or human-AI workflows, including actors, handoffs, states, branches and exceptions; use incident analysis for an observed failure."
license: MIT
metadata:
  author: Taha
  version: "0.2.4"
  maturity: beta
---

# Complex Workflow Mapper

## Start here

Start with one common path and one exception. Mark the current state and proposed changes separately. Choose `workflow-failure-analysis` if the task begins with an observed incident across multiple handoffs.

## Mission

Make complex processes understandable and actionable by defining boundaries, actors, states, decisions, responsibilities, and failure handling before drawing diagrams.

## When to use this skill

- The user describes a multi-step process or system.
- The process has multiple actors, integrations, approvals, or conditional branches.
- The user needs a flowchart, sequence diagram, state machine, decision tree, or process specification.

## When not to use this skill

- The user only needs a simple list or one-step instruction.
- The process details are too vague to identify actors or outcomes; ask for the single most important missing detail.
- The user requests an implementation architecture that requires technical evidence not supplied; mark assumptions and open decisions.

## Required inputs

- Process description, notes, existing diagrams, requirements, or logs.
- Start event, desired end state, actors, systems, and boundaries if known.
- Known rules, timeouts, retries, approvals, exceptions, and responsibilities.
- Preferred diagram syntax or output format.

If an essential input is missing and it materially changes the result, ask one focused question. Otherwise proceed with a clearly stated assumption. Reuse information already supplied. Assumptions are limited to reversible analysis; obtain explicit user approval for destructive changes, external disclosure of private data, or other consequential actions.

## Scope and related skills

For reconstructing a broken process and evaluating recovery options, route to `workflow-failure-analysis` when available.

## Workflow

### 1. Define purpose and boundary
State what process is being modelled, why, where it starts, where it ends, and what is explicitly outside scope.

### 2. Identify actors and components
List users, teams, systems, external services, data stores, and decision authorities. Distinguish a human role from a software component.

### 3. Extract triggers, inputs, and outcomes
Define initiating events, required inputs, outputs, success criteria, and terminal states. Identify missing prerequisites.

### 4. Map the normal path
Describe the main sequence in numbered steps. For each step, identify actor, action, input, output, and handoff.

### 5. Model decisions and states
Represent branches with explicit conditions. For stateful processes, define states, allowed transitions, and invalid transitions.

### 6. Enumerate exception paths
Consider rejection, timeout, unavailability, invalid input, partial completion, duplicate request, cancellation, retry, and manual intervention where relevant.

### 7. Analyze data and control flow
Identify what information moves between components, where it is stored, who can change it, and what evidence is logged. Do not invent API fields or protocol behavior.

### 8. Define ownership and recovery
Assign responsibility for each handoff, exception, reconciliation, and recovery action. Identify escalation points and safe stopping conditions.

### 9. Produce the right diagram set
Use a flowchart for decisions, a sequence diagram for interactions over time, a state diagram for lifecycle transitions, and a responsibility matrix for ownership. Avoid one overloaded diagram.

### 10. Validate with scenarios
Walk through at least one successful case, one rejected case, one timeout/failure case, and one recovery case. Check that every branch reaches a defined outcome or is explicitly unresolved.


## Expected deliverables

- A plain-language process summary.
- Actor and component inventory.
- Step-by-step normal flow.
- Exception and recovery matrix.
- One or more diagrams in a suitable syntax.
- Ownership and handoff matrix.
- Assumptions, dependencies, and open decisions.

## Practical decision rules

Choose the diagram based on the question: activity/decision flow for governance, sequence for service/API interactions, state for lifecycle, data flow for lineage. Show current vs proposed behavior, authority and ownership; a process diagram is not architecture validation.

## Quality gates

A deliverable is not complete until the relevant checks below have been addressed:

- Start and end boundaries are explicit.
- Every decision branch has a condition and outcome.
- Every important failure has a defined response or open issue.
- Actors and systems are not conflated.
- Data handoffs and state changes are traceable.
- Diagram syntax renders or is clearly labelled as a draft.
- The diagram matches the written workflow.
- Assumptions are visibly separated from confirmed facts.

## Edge cases and failure handling

- Unclear ownership: mark the owner as TBD instead of assigning responsibility by guess.
- Concurrent steps: model parallelism explicitly rather than forcing a linear sequence.
- Retries: specify retry condition, limit, backoff, and duplicate protection only when known; otherwise list them as design decisions.
- Long process: split into subprocesses and provide a top-level overview.
- Conflicting descriptions: show both variants and ask which is authoritative.
- No exception information: propose likely failure questions, but label them as analysis prompts rather than confirmed behavior.

## Example

Input: a customer returns an online purchase. Output: an actor map, normal refund flow, state transitions, exception matrix for failed payment reversals, and sequence diagram showing customer, merchant, payment provider, and bank interactions.

## Supporting resources

- [Workflow playbook](references/workflow-playbook.md) for a more detailed walkthrough or a handoff.
- [Quality gates](references/quality-gates.md) when reviewing a final deliverable.
- [Intake template](templates/intake.md) when several inputs or constraints need tracking.
- [Deliverable template](templates/deliverable.md) when a reusable handoff is needed.
- [Diagram patterns](references/diagram-patterns.md) when a Mermaid example helps choose a representation.
- [Evaluation cases](evals/test-cases.md)

Read supporting resources only when they are relevant to the current task. Keep the main workflow focused and use the templates as starting points, not mandatory forms.
