# Safe Batch File & Text Automator: quality gates

Use this checklist before delivering work. Mark each item as pass, fail, not applicable, or not verified.

- [ ] Dry-run is the default for modifications.
- [ ] The target root is explicit and validated.
- [ ] Source files are preserved or backed up before modification.
- [ ] The script handles Unicode and encoding errors visibly.
- [ ] Symlinks and unexpected file types are handled safely.
- [ ] Operations are logged without exposing file contents.
- [ ] Output is checked after execution.
- [ ] The script does not silently skip failures.

## Known edge cases

- Encoding cannot be decoded: skip and report the file; do not rewrite it with replacement characters.
- Name collision: stop or create a deterministic conflict report; never overwrite silently.
- Partial failure: report completed and failed items separately and provide a recovery plan.
- Network or cloud paths: confirm sync and permission behavior before bulk operations.
- Large files: set a size limit or process in a streaming manner.
- Dry-run mismatch: do not proceed to apply until the planned file set is reviewed.

## Review record

| Check | Status | Evidence / notes |
|---|---|---|
| Scope matches request | | |
| Inputs and assumptions are documented | | |
| Output is complete | | |
| Important claims or transformations are traceable | | |
| Edge cases were considered | | |
| Limitations are disclosed | | |
| Original data is preserved where required | | |
| Final output was inspected | | |

Do not mark a check as passed merely because the instruction exists. Record the evidence that the check was actually performed.
