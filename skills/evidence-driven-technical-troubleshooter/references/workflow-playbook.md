# Evidence-Driven Technical Troubleshooter: workflow playbook

## Purpose
Find the most likely cause of a technical problem through controlled tests while minimizing unnecessary changes and protecting working systems.

## Detailed operating notes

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


## Example
Input: an application fails after a dependency update. Output: an environment snapshot, hypotheses, a minimal version-compatibility test, a reversible fix, and regression checks.

## Operating discipline
- Keep the original inputs available for verification.
- Make assumptions explicit and distinguish them from observed facts.
- Prefer traceable intermediate artifacts over opaque transformations.
- Record unresolved questions rather than filling gaps with guesses.
- Adapt the workflow to the user's actual tools and constraints.
