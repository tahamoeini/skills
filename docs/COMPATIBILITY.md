# Compatibility

All packages follow the [Agent Skills specification](https://agentskills.io/specification) and can be read as Markdown instructions in other environments. No host-specific API or universal auto-activation is assumed.

| Host or context | Installation guidance | Validation status |
|---|---|---|
| Agent Skills-aware coding agents | Use complete folders. See [host paths and installation](INSTALL.md) for verified examples; confirm applicable scope. | Format verified by repository validator; activation not measured |
| Chat or other AI tools | Supply selected instructions and linked resources when needed; perform file operations through authorized tools. | Manual workflow; no automatic installation guarantee |
| Python helpers | Python 3.11+ recommended; install only the relevant requirements and review before execution. | Automated local tests and CI matrix configured |
| Word/VBA | Desktop Word with appropriate security settings and explicit permission; optional macros. | Target-version execution not verified |
| Research network access | Optional provider/API support and credentials as documented in the package; no network needed for offline checks. | Parser/registry tests are offline, not live API checks |

Host behavior, permissions, model selection, rendering and tool availability differ. Check the [OpenAI skill documentation](https://developers.openai.com/codex/skills/) and [Claude Code skill documentation](https://code.claude.com/docs/en/skills) for their current discovery, scope and loading requirements. Never lower host safety controls to make a skill run.
