---
name: evidence-driven-technical-troubleshooter
description: "Diagnose an observed software, dependency, configuration or runtime failure with logs, competing hypotheses, and a reversible fix; use workflow failure analysis for cross-party incidents."
license: MIT
metadata:
  author: Taha
  version: "0.2.4"
  maturity: beta
---

# Evidence-Driven Technical Troubleshooter

## Start here

Compare the last known working behavior with the current symptom. Choose the most informative safe check, then separate a confirmed fix from unresolved cause. Use redacted logs and authorized diagnostic tools.

## Mission

Find the most likely cause of a technical problem through controlled tests while minimizing unnecessary changes and protecting working systems.

## When to use this skill

- The user reports an error, failure, unexpected result, or unstable environment.
- Several possible causes exist and blind trial-and-error would be risky.
- The user needs a reproducible diagnosis and safe remediation plan.

## When not to use this skill

- The task requires bypassing security controls or disabling protections without a justified and authorized reason.
- The issue is an active security incident requiring incident-response procedures; prioritize containment and specialist escalation.
- The available evidence is insufficient to recommend a change; collect the missing evidence first.

## Required inputs

- Exact error message and when it occurs.
- Operating system, software versions, dependencies, and relevant configuration.
- Logs, commands, recent changes, and steps to reproduce.
- Expected behavior versus actual behavior.
- Constraints on downtime, data loss, network access, and rollback.

If an essential input is missing and it materially changes the result, ask one focused question. Otherwise proceed with a clearly stated assumption. Reuse information already supplied. Assumptions are limited to reversible analysis; obtain explicit user approval for destructive changes, external disclosure of private data, or other consequential actions.

## Scope and related skills

For AI model comparison plus diagnosis, route to `ai-model-evaluation-troubleshooter`. For failures across business and technical process steps, route to `workflow-failure-analysis` when those packages are available.

## Workflow

### 1. Capture the failure precisely
Record the exact error, timestamp, operation, expected result, actual result, and reproducible steps. Preserve the original log excerpt.

### 2. Establish the environment
Collect only relevant versions, paths, runtime details, hardware or service dependencies, and configuration. Redact secrets, tokens, private keys, and personal data.

### 3. Identify recent changes
Ask what changed immediately before the failure: updates, configuration, permissions, files, network, dependencies, or user actions. Treat timing as a clue, not proof.

### 4. Reproduce safely
Try to reproduce the issue in the smallest controlled environment. Avoid repeating actions that could corrupt data, trigger charges, or affect production.

### 5. Build competing hypotheses
List plausible causes and the evidence supporting or contradicting each. Separate observed facts from assumptions.

### 6. Design discriminating tests
Choose the smallest test that distinguishes hypotheses. Change one variable at a time and define the expected result before running the test.

### 7. Select the least invasive fix
Prefer a targeted configuration correction or reversible change over broad reinstalls, deletion, or environment replacement. Explain side effects and prerequisites.

### 8. Apply with rollback protection
Back up affected configuration or data, record the current state, and obtain authorization before making consequential changes.

### 9. Verify and regression-test
Confirm the original failure is resolved, check adjacent functionality, inspect logs, and verify that no new warnings or regressions appeared.

### 10. Document the resolution
Provide root-cause confidence, evidence, exact changes, commands, verification results, rollback steps, and preventive actions. If the cause remains uncertain, say so.


## Expected deliverables

- A concise problem statement.
- Environment and evidence inventory.
- Ranked hypotheses with supporting evidence.
- A diagnostic test plan.
- A minimal remediation plan.
- Verification and regression results.
- Rollback instructions and a reusable incident note.

## Practical decision rules

Capture an environment fingerprint (versions, OS, runtime, configuration and relevant resource constraints, redacted). Isolate dependencies where practicable, label reproduction confidence, define test and rollback criteria before mutation, verify the original symptom and regression paths, and stop if evidence cannot discriminate hypotheses or a fix exceeds scope.

## Quality gates

A deliverable is not complete until the relevant checks below have been addressed:

- The exact error is preserved rather than paraphrased.
- Facts, hypotheses, and conclusions are separated.
- Tests are designed to distinguish causes.
- Only one material variable changes per test where feasible.
- Destructive commands are not recommended casually.
- Secrets and sensitive data are redacted.
- The proposed fix is verified and regression-tested.
- Uncertainty and residual risk are explicit.

## Edge cases and failure handling

- Intermittent issue: collect timestamps, environment differences, and logs before changing configuration.
- No reproduction: document conditions and increase observability rather than claiming a root cause.
- Multiple errors: identify the first causal failure, not just downstream symptoms.
- Dependency conflict: inspect versions and dependency graph before reinstalling.
- Production impact: prioritize containment, rollback, and escalation over experimentation.
- Security indicators: preserve evidence and follow incident-response procedures; do not erase logs or disable controls.

## Example

Input: an application fails after a dependency update. Output: an environment snapshot, hypotheses, a minimal version-compatibility test, a reversible fix, and regression checks.

## Supporting resources

- [Workflow playbook](references/workflow-playbook.md) for a more detailed walkthrough or a handoff.
- [Quality gates](references/quality-gates.md) when reviewing a final deliverable.
- [Intake template](templates/intake.md) when several inputs or constraints need tracking.
- [Deliverable template](templates/deliverable.md) when a reusable handoff is needed.
- [Evaluation cases](evals/test-cases.md)

Read supporting resources only when they are relevant to the current task. Keep the main workflow focused and use the templates as starting points, not mandatory forms.
