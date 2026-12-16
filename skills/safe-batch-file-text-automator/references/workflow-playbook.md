# Safe Batch File & Text Automator: workflow playbook

## Purpose
Automate repetitive file and text work while protecting source data, making changes predictable, and providing a clear recovery path.

## Detailed operating notes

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


## Example
Input: a folder of Markdown files with an old phrase that must be replaced. Output: a dry-run report, a tested replacement script, backups outside the target folder, and a post-run validation summary.

## Operating discipline
- Keep the original inputs available for verification.
- Make assumptions explicit and distinguish them from observed facts.
- Prefer traceable intermediate artifacts over opaque transformations.
- Record unresolved questions rather than filling gaps with guesses.
- Adapt the workflow to the user's actual tools and constraints.
