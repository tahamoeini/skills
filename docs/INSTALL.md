# Installation and packaging

## Choose and inspect

Use the [catalog](../skills/README.md) or [registry](../skills/REGISTRY.json) to select the smallest skill suitable for the deliverable. Read the full package, including scripts, dependencies, licenses and evaluation limits. A public repository is not inherently trusted. Pin a reviewed commit; do not install automatically based only on title similarity.

Optional offline shortlist from a reviewed registry checkout:

```bash
python scripts/find_skills.py --query "product requirements acceptance criteria"
python scripts/find_skills.py --list-categories
python scripts/find_skills.py --query "MCP tool schema" --intent tool
```

This is curated lexical ranking, not semantic activation or authorization. Check the returned matched terms and negative-trigger cautions, then read each candidate's full instructions.

## Project-local paths

Examples checked against host documentation on 2026-12-30; use the repository root or the appropriate scoped project directory.

| Host | Example project-local location | Reference |
|---|---|---|
| Codex | `.agents/skills/` | [OpenAI skill scope and loading](https://developers.openai.com/codex/skills/) |
| Claude Code | `.claude/skills/` | [Claude Code skill discovery](https://code.claude.com/docs/en/skills) |
| GitHub Copilot CLI | `.github/skills/` | [GitHub Copilot CLI skills](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-skills) |
| Other hosts | See current host documentation | Host-specific configuration |

Replace `<host-skill-directory>` with the full project-specific path. Do not write to global or user-level locations unless requested.

Install only the selected packages for the project task. Host-visible inventory does not prove that every skill description will fit in a model's context or that a skill will be loaded. In a local Codex CLI smoke check, 55 project packages plus existing host skills triggered a context-budget warning: all descriptions were removed and 36 additional skills were omitted. See the [host pilot record](HOST-PILOT-2026-12-30.md).

## Manual installation

1. Obtain the repository at the reviewed commit using Git or the host's supported download mechanism. Keep its MIT license with the distributed copy.
2. Identify the host's supported project-local skill directory from its documentation or existing configuration. Do not invent a path or modify host rules without permission.
3. Copy the complete selected folder from `skills/`, preserving the directory name and relative resources. Do not overwrite an existing version. Inspect before using.
4. Verify `SKILL.md`, the name and local references. Follow the workflow manually if the host does not discover skills automatically. Restart/reload only if the host requires it.

Manual copying is the simplest route, but it does not verify package hashes or record provenance. Use the reviewed-checkout installer when those checks are needed; it is deliberately explicit about the destination and does not auto-detect or modify host configuration.

## Reviewed-checkout installer

Python 3.11+ and Git; run from a clean, pinned clone. This tool copies and verifies files; it does not fetch code, execute package scripts, install dependencies, configure the host or enable automatic activation.

```bash
python scripts/install_skill.py product-management-and-specification --source-commit <reviewed-full-sha> --target <host-skill-directory>
python scripts/install_skill.py product-management-and-specification --source-commit <reviewed-full-sha> --target <host-skill-directory> --apply
```

The first invocation previews. Save the JSON result for provenance. A destination that exists is a conflict, not an update. The installer canonicalizes ancestor aliases (including platform paths such as macOS `/var`) while rejecting a symlink at the destination itself. It stages and verifies every requested package before publishing any. If ordinary publication fails, it attempts to remove only package directories it created and can verify as unchanged; it leaves the journal and staging data for recovery. A concurrent change or failed rollback is preserved and reported. Run against a quiescent project tree and inspect the journal before retrying.

The installer records a local manifest under `.taha-skill-installs/`, including source commit, package versions and hashes. Hashes verify package consistency at the pinned revision, not publisher identity or security. Preserve the repository's root MIT license when distributing skills. The tool does not update an existing package; inspect and back it up separately before replacement.

## Optional package dependencies

Install only dependencies required by the selected utility. Skill-level `requirements.txt` files document standalone package needs. `requirements-dev.txt` is the consolidated superset used to validate the repository; CI checks that shared constraints agree.

## Build standalone archives

```bash
python scripts/package_skills.py --output /path/to/new-output-directory
```

Packages are exported separately with their license and an archive hash manifest. This is a local export, not a signed release. See the [release process](RELEASES.md).
