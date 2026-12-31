# Four skills-directory benchmarks

Reviewed 31 December 2026. This is a design review of the four references supplied by the maintainer, grounded in their published pages and the repository state reviewed on this date. It compares visible practices; it is not a head-to-head quality or security benchmark.

| Reference | What it presents better or more explicitly | Current analogue and gap in this repository | What we are applying |
|---|---|---|---|
| [Microsoft AI Skills Navigator](https://support.microsoft.com/en-us/viva/learning/learning-agent-ai-skills-navigator) | Role-, product-, skill- and certification-goal playlists connect a person's goal to curated courses, videos, sessions and credentials alongside organizational learning content. | `docs/TASK-PATHS.md` routes tasks to outputs, but is less visible as a guided starting point and has few example paths. This collection is a task library, so it should borrow the navigation pattern rather than imitate a learning catalog. | Add short role/goal journeys for researchers, product owners, skill maintainers and host evaluators; link them from the repository front page. Each step names its output and stop condition. |
| [AI Hero](https://www.aihero.dev/skills) | It puts install and update instructions close to the catalog, separates routes by host, and identifies where a managed Claude plugin updates automatically. | This repository already has the canonical [installation guide](INSTALL.md) and a reviewed-checkout installer. The missing detail was the distinction between obtaining a newer package and asking a host to reload local files, plus precise update behavior for each host. | Make `docs/INSTALL.md` the single host/update matrix. State that this repository's installer is no-clobber and does not auto-update packages; host reload commands do not fetch newer package content. |
| [AI-SKILLS](https://ai-skills.top/aboutus/about) | Its discovery pages make source, author, update history and repository popularity visible as separate signals. | Our catalog already shows version; `docs/QUALITY.md` and `scripts/skill_status.py` expose per-package revision and path-change dates, but that provenance route is not easy to find from the catalog. | Put a direct provenance/freshness route in the generated catalog and document what the report can and cannot establish. Do not treat stars, recency or listing as skill-quality evidence. |
| [AgenticSkills methodology](https://agenticskills.io/methodology) | It publishes inclusion and delisting rules, separates editorial ranks from source-backed metrics, and distinguishes reviewed/tested submissions from older entries selected against criteria. | Our contribution, deprecation, quality and security rules exist but are spread across separate documents. We avoid ranking skills, and measured host outcomes remain unavailable for blocked pilot attempts. | Add one catalog-governance policy that joins admission, corrections, retirement, provenance, evaluation labels and commercial disclosure. Keep designed cases, structural checks and observed host results distinct. |

## What the comparisons do not establish

- A large catalog, stars, recent commits, or a polished playlist does not demonstrate that a skill works safely or produces good output.
- A host's ability to list a package is separate from loading its instructions, following them, and meeting the requested acceptance criteria.
- The four sites are not equivalent products: one is a learning navigator, two are skill directories, and one is an author-maintained skill collection. Their practices transfer selectively.
- The dated Codex, Claude Code and Copilot smoke observations in [the host pilot record](HOST-PILOT-2026-12-30.md) were blocked before a scored workflow run. They are not evidence that this repository is better or worse than these references.

## Applied changes

The repository now has a more discoverable goal-based route in [task paths](TASK-PATHS.md), a host-specific package/update/reload table in [installation](INSTALL.md), a one-command provenance pointer in the generated catalog, and [catalog governance](CATALOG-GOVERNANCE.md). The remaining evidence gap is a measured host pilot after the documented access and context-loading blockers are resolved.

## Sources

- [Microsoft: AI Skills Navigator in Learning Agent](https://support.microsoft.com/en-us/viva/learning/learning-agent-ai-skills-navigator)
- [AI Hero: AI Skills for Real Engineers](https://www.aihero.dev/skills)
- [AI-SKILLS: About](https://ai-skills.top/aboutus/about)
- [AgenticSkills: Methodology](https://agenticskills.io/methodology)
- Official host behavior: [Codex skills](https://developers.openai.com/codex/skills/), [Claude Code skills](https://code.claude.com/docs/en/skills), and [GitHub Copilot CLI skills](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-skills)
