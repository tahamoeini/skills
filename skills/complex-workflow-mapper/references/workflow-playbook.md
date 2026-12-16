# Complex Workflow Mapper: workflow playbook

## Purpose
Make complex processes understandable and actionable by defining boundaries, actors, states, decisions, responsibilities, and failure handling before drawing diagrams.

## Detailed operating notes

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


## Example
Input: a customer returns an online purchase. Output: an actor map, normal refund flow, state transitions, exception matrix for failed payment reversals, and sequence diagram showing customer, merchant, payment provider, and bank interactions.

## Operating discipline
- Keep the original inputs available for verification.
- Make assumptions explicit and distinguish them from observed facts.
- Prefer traceable intermediate artifacts over opaque transformations.
- Record unresolved questions rather than filling gaps with guesses.
- Adapt the workflow to the user's actual tools and constraints.
