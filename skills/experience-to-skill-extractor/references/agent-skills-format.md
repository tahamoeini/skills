# Agent Skills format reference

This package targets the open Agent Skills folder convention.

## Minimum structure

```text
skill-name/
├── SKILL.md
├── scripts/       # optional executable helpers
├── references/    # optional on-demand guidance
└── assets/        # optional templates and static resources
```

## SKILL.md metadata

Every skill needs YAML frontmatter containing:
- `name`: 1–64 characters; lowercase letters, digits, and hyphens; no leading/trailing hyphen or repeated `--`; must match the folder name.
- `description`: 1–1024 characters; state what the skill does and when it should activate.

Optional metadata may include a license, compatibility notes, and string-valued metadata such as author and version. Do not add experimental fields such as `allowed-tools` unless the target agent supports them and the package needs them.

## Progressive disclosure

Keep the activation description specific. Put the main repeatable workflow in `SKILL.md`, and move detailed references, templates, and examples into focused supporting files. Keep the main instruction file concise (the commonly recommended target is fewer than 500 lines) and avoid deeply nested reference chains.

## Portability and validation

- Keep tool names and installation paths out of the portable core unless they are essential.
- Document optional integrations and fallback outputs.
- Make scripts self-contained or document dependencies, error handling, and safe use.
- Test the skill in a clean agent context with normal, edge, and failure cases.
- Verify that the skill folder name and frontmatter `name` match exactly.

## Specification links

- Open Agent Skills specification: https://agentskills.io/specification
- Authoring guidance: https://agentskills.io/skill-creation/best-practices
- Trigger descriptions: https://agentskills.io/skill-creation/optimizing-descriptions

The format defines the package structure; it does not guarantee that every agent supports every optional field, script language, or tool integration.
