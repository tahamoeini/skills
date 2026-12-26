# Artifact validation profiles

Canonical profile JSON files ship in [`skills/artifact-acceptance-auditor/profiles/`](../../skills/artifact-acceptance-auditor/profiles/) so the auditor remains usable when installed by itself. The JSON Schema used to validate them remains at [`schemas/artifact-profile.schema.json`](../../schemas/artifact-profile.schema.json).

Use the smallest profile that covers the artifact and mandatory requirements. Profiles define checks and evidence; they do not imply that a suitable tool is installed. Delegate specialized work to the named skill and record method/version.

An artifact cannot pass if a mandatory criterion remains unverified. Report automation, manual review, blocked checks and limitations separately. Adapt the profile to the user's requirements and preserve the original artifact during independent acceptance review.

| Profile | Primary skill | Focus |
|---|---|---|
| [software](../../skills/artifact-acceptance-auditor/profiles/software.json) | software-requirements-specifier | Build, behavior, security, regression and traceability |
| [docx](../../skills/artifact-acceptance-auditor/profiles/docx.json) | multilingual-document-formatter-qa | Structure, content preservation, render and accessibility |
| [google-docs](../../skills/artifact-acceptance-auditor/profiles/google-docs.json) | multilingual-document-formatter-qa | API capability, saved readback, direction and rendering |
| [pptx](../../skills/artifact-acceptance-auditor/profiles/pptx.json) | presentation-architecture-and-storytelling | Slide order, notes, content, overflow and render |
| [dataset](../../skills/artifact-acceptance-auditor/profiles/dataset.json) | data-quality-validation-auditor | Schema, data quality, lineage, privacy and fitness |
| [research-document](../../skills/artifact-acceptance-auditor/profiles/research-document.json) | artifact-acceptance-auditor | Claims, sources, methods, citations and limitations |
| [persian-rtl](../../skills/artifact-acceptance-auditor/profiles/persian-rtl.json) | multilingual-document-formatter-qa | RTL, Unicode, mixed direction and target render |
| [acquisition](../../skills/artifact-acceptance-auditor/profiles/acquisition.json) | verified-artifact-acquisition | Source, license, integrity, installation and runtime |
