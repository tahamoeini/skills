---
name: safe-batch-file-text-automator
description: "Coordinate batch workflows that combine scoped UTF-8 text replacement and regular-file moves; use the focused specialist for a single operation. Conversion and archive extraction require separate reviewed tools."
license: MIT
metadata:
  author: Taha
  version: "0.2.6"
  maturity: beta
---

# Safe Batch File & Text Automator

## Tool scope and host enforcement

Read scoped input files and plans; default to preview. Apply modifications only with explicit user authorization, bounded paths, and rollback records. No network. These are intended limits, not runtime permissions. Verify the host can enforce the stated scope and prompts; if not, offer a plan or manual instructions instead of executing helpers.

## Start here

Define operation order and confirm dependencies between stages. If content replacement follows a rename, record the path mapping and validate it before editing. The text helper handles bounded exact UTF-8 replacement; the move helper handles validated regular-file moves on a compatible same filesystem.

Preview exact UTF-8 text changes with `python scripts/safe_replace.py --root ./drafts --glob '*.md' --find 'old term' --replace 'new term'`. See `--help` for scope and apply options.

## Mission

Automate repetitive file and text work while protecting source data, making changes predictable, and providing a clear recovery path.

## When to use this skill

- The request combines batch text replacement with regular-file moves or renames and needs a reviewed sequence across those steps.
- The user needs one inventory and operation plan coordinating those supported steps.

## When not to use this skill

- The operation is destructive and the user has not authorized it.
- The source format is unknown or binary and no safe parser is available.
- The request is only text replacement; use `safe-batch-text-replacement`.
- The request is only regular-file renaming or moving; use `safe-file-batch-organizer`.
- The request requires archive extraction, content conversion, or another operation without a separately reviewed parser/tool.
- The requested automation would bypass access controls, exfiltrate data, or damage systems.

## Required inputs

- Root folder and exact scope.
- File types and naming patterns to include or exclude.
- Transformation rules and examples of expected output.
- Operating system and available runtime.
- Backup location, overwrite policy, and validation criteria.

If an essential input is missing and it materially changes the result, ask one focused question. Otherwise proceed with a clearly stated assumption. Reuse information already supplied. Assumptions are limited to reversible analysis; obtain explicit user approval for destructive changes, external disclosure of private data, or other consequential actions.

## Scope and related skills

For text-only replacement, route to `safe-batch-text-replacement`. For regular-file renaming or moving, route to `safe-file-batch-organizer`. Keep this skill for a combined workflow that needs both supported operation types in sequence. Its helpers do not convert file contents or extract archives. Do not imply that a separately reviewed parser is included in this package.

## Workflow

### 1. Translate the request into an operation contract
Define the exact files in scope, transformation, exclusions, expected output, and whether the task is read-only, additive, or modifying.

### 2. Inventory before touching files
List candidate files, sizes, types, and counts. Detect unexpected extensions, duplicate names, symlinks, and nested folders. Do not assume the current directory is the intended root.

### 3. Define safety controls
Default to dry-run. Require explicit apply confirmation for modifications. Keep backups outside the target tree when possible. Never delete or overwrite by default.

### 4. Test on a small sample
Use representative files including empty files, Unicode names, unusual whitespace, large files, and files that should be excluded. Compare expected and actual output.

### 5. Implement deterministic behavior
Use explicit encodings, stable ordering, bounded file selection, clear error handling, and idempotent operations where possible. Avoid shell string concatenation for untrusted paths.

### 6. Protect originals
Before modifying a file, preserve a backup or use a reversible output directory. Write to a temporary file and replace atomically only after successful validation.

### 7. Log each action
Record source path, destination path, operation, status, number of changes, warnings, and backup location. Avoid logging sensitive file contents.

### 8. Validate results
Check file counts, expected names, encoding, content patterns, hashes where appropriate, and successful reopening in the target application.

### 9. Provide rollback
Explain how to restore backups and identify any operations that cannot be reversed automatically. Never claim rollback is available if no backup exists.

### 10. Deliver reproducibly
Provide the script, dependencies, command examples, dry-run output, test results, and limitations. Keep user-specific paths out of reusable scripts.


## Expected deliverables

- A file inventory and operation plan.
- A reusable script or command sequence.
- A dry-run report.
- A backup or reversible output strategy.
- An execution log.
- A validation report and rollback instructions.

## Practical decision rules

The complete package includes safe_replace.py, file_plan.py and plan_apply.py. Plan ordered stages, verify constraints before each stage, apply only the requested stage and stop on partial failure. Text replacement requires an independent backup outside the target root. The staged mover requires hard-link support and a quiescent same-filesystem tree; its actual link operation is authoritative for cross-device errors. Its journal and staged originals are not an independent backup. See the mover help and preserve its journal.

## Quality gates

A deliverable is not complete until the relevant checks below have been addressed:

- Dry-run is the default for modifications.
- The target root is explicit and validated.
- Text replacements have an independent backup; staged-move recovery limits are explained.
- The script handles Unicode and encoding errors visibly.
- Symlinks and unexpected file types are handled safely.
- Operations are logged without exposing file contents.
- Output is checked after execution.
- The script does not silently skip failures.

## Edge cases and failure handling

- Encoding cannot be decoded: skip and report the file; do not rewrite it with replacement characters.
- Name collision: stop or create a deterministic conflict report; never overwrite silently.
- Partial failure: report completed and failed items separately and provide a recovery plan.
- Network or cloud paths: confirm sync and permission behavior before bulk operations.
- Large files: set a size limit or process in a streaming manner.
- Dry-run mismatch: do not proceed to apply until the planned file set is reviewed.

## Example

Input: a folder of Markdown files with an old phrase that must be replaced. Output: a dry-run report, a tested replacement script, backups outside the target folder, and a post-run validation summary.


Before running a helper, confirm its inputs and write scope. Limit reports and diffs to data appropriate for the intended audience.

## Supporting resources

- [Workflow playbook](references/workflow-playbook.md) for a more detailed walkthrough or a handoff.
- [Quality gates](references/quality-gates.md) when reviewing a final deliverable.
- [Intake template](templates/intake.md) when several inputs or constraints need tracking.
- [Deliverable template](templates/deliverable.md) when a reusable handoff is needed.
- [Evaluation cases](evals/test-cases.md)

Read supporting resources only when they are relevant to the current task. Keep the main workflow focused and use the templates as starting points, not mandatory forms.

## Persian and mixed-language artifact handoff

When creating or editing Persian content, apply the multilingual-document-formatter-qa Persian profile and the relevant format profile before delivery. Confirm Persian paragraphs are RTL; prefer justified prose, otherwise right-aligned, with right/center headings. Check contextual Persian punctuation, ordinary neutral characters' proofing language where supported, ZWNJ, appropriate fonts, mixed-script order, and suitable horizontally/vertically centered table cells. Preserve foreign-language content, formulas, links and identifiers. Reopen and render the actual artifact; distinguish verified properties from unsupported or unchecked ones.
