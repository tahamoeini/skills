# Compatibility

All packages follow the [Agent Skills specification](https://agentskills.io/specification) and can be read as Markdown instructions in other environments. No host-specific API or universal auto-activation is assumed.

| Host or context | Installation guidance | Validation status |
|---|---|---|
| Codex CLI 0.174.0 | See the [canonical host path and update table](INSTALL.md#project-local-paths). | Project inventory was visible. With all 55 packages plus existing host skills, the CLI warned that descriptions were removed and 36 additional skills omitted. A smoke case selected `artifact-acceptance-auditor`, but the saved approval reviewer blocked its `SKILL.md` read; no quality score was recorded. |
| Claude Code CLI 2.1.258 bundled with VS Code | See the [canonical host path and update table](INSTALL.md#project-local-paths). | A read-only smoke request returned HTTP 403 before model tokens were used; no host outcome was measured. |
| GitHub Copilot CLI 1.0.68 | See the [canonical host path and update table](INSTALL.md#project-local-paths). | CLI inventory listed all 55 project packages. A model smoke request was blocked because the CLI had no authentication information; no host outcome was measured. |
| Other Agent Skills-aware coding agents | Use complete folders. See [host paths and installation](INSTALL.md) for examples; confirm the applicable scope and current host behavior. | Metadata and package structure checked; runtime activation and output quality remain unmeasured |
| Chat or other AI tools | Supply selected instructions and linked resources when needed; perform file operations through authorized tools. | Manual workflow; no automatic installation guarantee |
| Python helpers | Python 3.11+; install only the relevant requirements and review before execution. | Automated unit tests run on Ubuntu, Windows and macOS 15 with Python 3.11/3.12 |
| Reviewed-checkout installer | Clean Git checkout pinned to a full commit; project-local destination only. | Preview, integrity, symlink-alias, no-clobber and rollback cases covered by regression tests |
| Word/VBA | Desktop Word with appropriate security settings and explicit permission; optional macros. | Target-version execution not verified |
| Research network access | Optional provider/API support and credentials as documented in the package; no network needed for offline checks. | Parser/registry tests are offline, not live API checks |

A Linux container CI job exercises the unit suite on the runner's container filesystem and includes a regression that simulates an OverlayFS-style `st_dev` mismatch while preserving a real same-filesystem hard-link operation. The multi-OS matrix remains the authoritative coverage for host OS behavior.

Host behavior, permissions, model selection, rendering and tool availability differ. The smoke observations above are environment-specific and do not establish general host compatibility. Read the [host pilot record](HOST-PILOT-2026-12-30.md) for exact blockers. Check the [OpenAI skill documentation](https://developers.openai.com/codex/skills/), [Claude Code skill documentation](https://code.claude.com/docs/en/skills), and [GitHub Copilot CLI skills](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-skills) for current discovery, scope and loading requirements. Never lower host safety controls to make a skill run.
