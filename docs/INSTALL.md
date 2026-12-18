# Installation and packaging

## Choose and inspect

Use the [catalog](../skills/README.md) or [registry](../skills/REGISTRY.json) to select the smallest skill suitable for the deliverable. Read the full package, including scripts, dependencies, licenses and evaluation limits. A public repository is not inherently trusted. Pin a reviewed commit; do not install automatically based only on title similarity.

Optional offline shortlist from a reviewed registry checkout:

```bash
python scripts/find_skills.py --query "product requirements acceptance criteria"
python scripts/find_skills.py --list-categories
```

This is keyword ranking, not semantic activation or authorization. Check the returned negative triggers and read each candidate's full instructions.

## Project-local paths

Examples verified against host documentation on 2026-12-18; use the repository root or the appropriate scoped project directory.

| Host | Example project-local location | Reference |
|---|---|---|
| Codex | `.agents/skills/` | [OpenAI skill scope and loading](https://developers.openai.com/codex/skills/) |
| Claude Code | `.claude/skills/` | [Claude Code skill discovery](https://code.claude.com/docs/en/skills) |
| Other hosts | See current host documentation | Host-specific configuration |

Replace `<host-skill-directory>` below with the full project-specific path. Do not write to global or user-level locations unless requested.

## Manual installation

1. Obtain the repository at the reviewed commit using Git or the host's supported download mechanism. Keep its MIT license with the distributed copy.
2. Identify the host's supported project-local skill directory from its documentation or existing configuration. Do not invent a path or modify host rules without permission.
3. Copy the complete selected folder from `skills/`, preserving the directory name and relative resources. Do not overwrite an existing version. Inspect before using.
4. Verify `SKILL.md`, the name and local references. Follow the workflow manually if the host does not discover skills automatically. Restart/reload only if the host requires it.

## Reviewed-checkout installer

Python 3.11+ and Git; run from a clean, pinned clone. This tool copies and verifies files; it does not fetch, execute scripts, install dependencies, configure the host or enable automatic activation.

```bash
python scripts/install_skill.py product-management-and-specification --source-commit <reviewed-full-sha> --target <host-skill-directory>
python scripts/install_skill.py product-management-and-specification --source-commit <reviewed-full-sha> --target <host-skill-directory> --apply
```

The first invocation previews. Save the JSON result for provenance. A destination that exists is a conflict, not an update. Work in a quiescent tree. Review backups and ownership before replacing or removing a package. On an incomplete install, inspect the reported newly created directory; do not delete unrelated files. The hashes verify package consistency at the pinned revision, not publisher identity or security. Preserve the root MIT license when distributing skills.

## Build standalone archives

```bash
python scripts/package_skills.py --output /path/to/new-output-directory
```

Packages are exported separately with their license and an archive hash manifest. This is a local export, not a signed release. See [release process](RELEASES.md).
