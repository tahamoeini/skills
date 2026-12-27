---
name: experience-to-skill-extractor
description: "Extract a portable Agent Skill from a repeatable workflow, execution trace or documented process, including decision rules, reusable resources and evaluation cases. Not for installing existing skills."
license: MIT
metadata:
  author: Taha
  version: "0.2.4"
  maturity: beta
---

# Experience-to-Skill Extractor

## Start here

Extract the happy path and one hard exception from a real example. Use synthetic inputs in public fixtures. If a repeatable step needs code, document how to run it and what it changes.

## Mission

Help people convert practical experience into a reusable capability without copying private data, overfitting to one person's environment, or mistaking a one-off prompt for a validated workflow.

## When to use this skill

- The user describes a repeated task, complex workflow, or hard problem they have solved.
- The user wants to create, document, package, evaluate, or publish an AI skill.
- The user has examples, artifacts, corrections, checklists, scripts, or lessons that can reveal a repeatable method.

## When not to use this skill

- The user only wants a one-off prompt and does not want a reusable workflow.
- The process is not understood well enough to separate facts from assumptions; conduct discovery first.
- The source material contains private or confidential data that has not been approved for reuse; redact or obtain permission before extraction.

## Required inputs

- Description of the problem and intended users.
- Examples of inputs, outputs, successful runs, failures, and corrections.
- Steps the person followed, decisions they made, and tools used.
- Known constraints, edge cases, and quality criteria.
- Publication target, compatibility needs, attribution, and license preference.

If an essential input is missing and it materially changes the result, ask one focused question. Otherwise proceed with a clearly stated assumption. Reuse information already supplied. Assumptions are limited to reversible analysis; obtain explicit user approval for destructive changes, external disclosure of private data, or other consequential actions.

## Scope and related skills

For repository-wide design guidance, read the Agent Skills specification and this repository's contribution guidance; do not copy private workflows or credentials into public packages.

## Workflow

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


## Expected deliverables

- A problem statement and target-user profile.
- A reconstructed workflow and decision table.
- A portable SKILL.md with valid metadata.
- Focused references and reusable templates.
- Scripts only where they are safe, necessary, and tested.
- Evaluation cases and acceptance rubric.
- A privacy and licensing checklist.
- A release note and version/maturity statement.

## Practical decision rules

Extract from successful and failed traces, user corrections and observed constraints; generalize personal details and separate transferable procedure from one-off context. Before publication, validate package structure, local resources, positive/negative scenarios, script permissions, provenance, reuse rights and privacy. Do not equate validation with actual model evaluation.

## Quality gates

A deliverable is not complete until the relevant checks below have been addressed:

- The workflow solves a real, recurring problem.
- Instructions are generic and portable beyond the original user.
- Personal and confidential data are removed.
- The skill distinguishes confirmed procedure from proposed improvements.
- Activation description clearly states what it does and when to use it.
- SKILL.md is concise and supporting materials use progressive disclosure.
- Scripts are tested and include safety controls.
- Evaluation cases test normal, edge, and failure behavior.
- Creator attribution and license terms are explicit.

## Edge cases and failure handling

- Only one successful example: label the skill as a prototype and request more cases.
- Conflicting procedures: preserve variants or identify a decision rule; do not merge incompatible processes.
- Private source artifacts: extract generalized lessons and discard identifying content.
- Tool-specific process: create a portable core plus optional tool-specific adapter.
- No objective quality gate: help define measurable acceptance checks before claiming the skill is ready.
- Unclear license: require documented redistribution rights and licensing authority before including third-party content.

## Example

Input: a professional explains a recurring process for reviewing large document revisions and supplies examples of false positives. Output: a generalized skill with a move-detection workflow, templates, edge-case tests, and no original document content.

## Supporting resources

- [Workflow playbook](references/workflow-playbook.md) for a more detailed walkthrough or a handoff.
- [Quality gates](references/quality-gates.md) when reviewing a final deliverable.
- [Intake template](templates/intake.md) when several inputs or constraints need tracking.
- [Deliverable template](templates/deliverable.md) when a reusable handoff is needed.
- [Evaluation cases](evals/test-cases.md)
- [Agent Skills format reference](references/agent-skills-format.md)

Read supporting resources only when they are relevant to the current task. Keep the main workflow focused and use the templates as starting points, not mandatory forms.
