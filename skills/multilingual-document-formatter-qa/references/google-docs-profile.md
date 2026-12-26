# Google Docs verification profile

## Before editing
Check current official Google Docs API documentation and the actual connector/tool available in the host. Record the document identity, revision, authorized scope and operations exposed. Do not assume that a capability available in the API is exposed by the current agent.

## Structural checks
Inspect paragraph direction separately from alignment; named styles and heading semantics; text runs and text-style ranges; page breaks and section behavior; tables and cell order; links and bookmarks; language metadata; and document revision after save. Confirm that edits did not remove unrelated content or links.

## Readback and rendering
Read the saved document again and compare the relevant fields with the intended changes. If possible, export or inspect a rendered PDF using the target workflow. Record renderer and date. A successful update response is not evidence that every requested change persisted or rendered correctly.

## Evidence and limits
Report the specific API/tool calls, fields changed, readback result and visual evidence. If no readback or visual inspection is available, mark those checks unverified. Do not report full Google Docs QA based on a local DOCX inspection.
