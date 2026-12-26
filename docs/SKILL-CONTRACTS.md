# Shared skill contracts

These conventions help skills exchange useful work without introducing a mandatory runtime protocol. A skill may omit a field that does not apply, but it should not silently invent one.

## Inputs
State the requested outcome, supplied evidence, relevant constraints, target environment, permissions and artifact revision. Reuse known context. Label missing information that could materially change safety or correctness.

## Outputs
Name the deliverable and expected structure. Distinguish facts, assumptions, proposals, estimates and unknowns. Preserve source identity and requirement identifiers where available.

## Preconditions and dependencies
List essential inputs, supported tools or formats, optional companion skills and external services. Verify actual capability before relying on it. A relationship in the catalog is routing guidance, not an installed dependency.

## Errors and escalation
Report what failed, where, under which version/configuration, and whether the task can safely continue. Stop on material privacy, licensing, authority or destructive-operation ambiguity. Give an actionable next step.

## Evidence and acceptance
For every material claim of completion, identify an artifact, result, source or observation. Record method, revision, date and limitations. File existence, structural validity, test success and visual acceptance are different claims.

## Handoffs
Pass only the context needed for the next stage: objective, stable requirement IDs, decisions, assumptions, evidence, open issues, artifact revision and next action. Do not promote a proposal to an approval or an unverified state to a pass.
