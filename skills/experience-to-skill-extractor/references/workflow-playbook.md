# Experience-to-Skill Extractor: workflow playbook

## Purpose
Help people convert practical experience into a reusable capability without copying private data, overfitting to one person's environment, or mistaking a one-off prompt for a validated workflow.

## Detailed operating notes

### 1. Define the reusable problem
Describe the problem in user-neutral terms. Identify who experiences it, what triggers the workflow, what a successful result looks like, and what is out of scope.

### 2. Collect experience evidence
Ask for concrete examples: original request, source artifacts, steps taken, rejected attempts, corrections, final output, and how success was checked. Do not rely only on a retrospective summary if artifacts are available.

### 3. Separate procedure from personal context
Remove names, employer details, internal systems, credentials, private paths, personal data, and project-specific content unless the user explicitly authorizes reuse. Generalize environment-specific steps.

### 4. Reconstruct the workflow
Map stages, inputs, decisions, outputs, dependencies, handoffs, and stopping conditions. Distinguish what the person did from what an AI assistant suggested.

### 5. Extract decision rules
Convert repeated judgments into explicit rules where possible. Record when a human decision is still required and what evidence supports the decision.

### 6. Capture failures and edge cases
Identify failed attempts, ambiguous inputs, exceptions, recovery actions, and conditions where the workflow should stop or ask for help.

### 7. Define quality gates
Translate the person's acceptance criteria into observable checks. Prefer testable statements over vague goals such as 'make it perfect'.

### 8. Design the skill package
Create a concise activation description, a focused SKILL.md, and separate reference files, templates, scripts, and assets as needed. Follow the Agent Skills directory and metadata conventions.

### 9. Build evaluations
Create representative positive, negative, and edge-case tests. Define expected behavior and a scoring rubric. Include at least one case where the skill should refuse to guess or ask a clarifying question.

### 10. Test portability and publish safely
Test with a clean context and generic examples. Remove private data, check licensing of included assets, document dependencies, version the skill, and state its maturity honestly.


## Example
Input: a professional explains a recurring process for reviewing large document revisions and supplies examples of false positives. Output: a generalized skill with a move-detection workflow, templates, edge-case tests, and no original document content.

## Operating discipline
- Keep the original inputs available for verification.
- Make assumptions explicit and distinguish them from observed facts.
- Prefer traceable intermediate artifacts over opaque transformations.
- Record unresolved questions rather than filling gaps with guesses.
- Adapt the workflow to the user's actual tools and constraints.
