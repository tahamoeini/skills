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

Host paths and refresh behavior checked against official host documentation on 2026-12-31; use the repository root or the appropriate scoped project directory.

| Host | Example project-local location | Host notices local changes | How to obtain a newer package |
|---|---|---|---|
| [Codex](https://developers.openai.com/codex/skills/) | `.agents/skills/` | Detects skill file changes; restart Codex if a change does not appear. | Update the reviewed repository checkout, then deliberately replace the installed package using the procedure below. Codex reload does not fetch a newer repository revision. |
| [Claude Code](https://code.claude.com/docs/en/skills) | `.claude/skills/` | Watches local skill directories and picks up `SKILL.md` edits in the current session; use `/reload-skills` if a new skill does not appear. | Update the reviewed repository checkout, then deliberately replace the installed package. Local-file watching does not update its source checkout. Managed plugins can have their own update behavior. |
| [GitHub Copilot CLI](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-skills) | `.github/skills/` (the CLI also supports `.agents/skills/` and `.claude/skills/`) | Use `/skills reload` after adding a skill during a session. Check the discovered skill with `/skills get <name>`; start a new session if changed instructions are not reflected. | [`gh skill update <name>`](https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/add-skills) is documented for packages installed through GitHub CLI `gh skill`. This repository's installer writes its own provenance manifest and does not create `gh skill` update metadata. |
| Other hosts | Current host documentation only | Check the host's loading, caching and reload behavior before relying on a change. | Use that host's documented updater or a reviewed manual replacement. |

The install path, package source and host reload are separate. A host can reload a local package without acquiring a newer version, and a repository checkout can advance without changing a copied package.

Replace `<host-skill-directory>` with the full project-specific path. Do not write to global or user-level locations unless requested.

Install only the selected packages for the project task. Host-visible inventory does not prove that every skill description will fit in a model's context or that a skill will be loaded. In a local Codex CLI smoke check, 55 project packages plus existing host skills triggered a context-budget warning: all descriptions were removed and 36 additional skills were omitted. See the [host pilot record](HOST-PILOT-2026-12-30.md).

## Manual installation

1. Obtain the repository at the reviewed commit using Git or the host's supported download mechanism. Keep its MIT license with the distributed copy.
2. Identify the host's supported project-local skill directory from its documentation or existing configuration. Do not invent a path or modify host rules without permission.
3. Copy the complete selected folder from `skills/`, preserving the directory name and relative resources. Do not overwrite an existing version. Inspect before using.
4. Verify `SKILL.md`, the name and local references. Follow the workflow manually if the host does not discover skills automatically. Restart/reload only if the host requires it.

Manual copying is the simplest route, but it does not verify package hashes or record provenance. Use the reviewed-checkout installer when those checks are needed; it is deliberately explicit about the destination and does not auto-detect or modify host configuration.

## Update a package from this repository

This repository does not provide automatic package updates. The reviewed-checkout installer refuses an existing destination and does not replace packages in place. To update safely:

1. Fetch the desired repository revision and review its full commit SHA and changelog.
2. Preview and install the selected package into a clean staging target with `scripts/install_skill.py`.
3. Compare the complete staged package with the installed package, including references, templates, scripts and license. Review the staged install manifest and hashes.
4. Back up the installed folder, replace it with the reviewed staged folder, then verify the package path and its host-visible version. Keep recovery material until verification succeeds.
5. Use the host-specific reload behavior in the table above. Record the source revision and package version used.

Do not treat `git pull`, `/reload-skills`, or restarting a host as a package update. Those actions respectively change a source checkout or ask a host to rediscover files; they do not by themselves replace a copied package. Do not mix update managers for the same installed folder.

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
