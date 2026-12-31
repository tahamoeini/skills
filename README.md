# TAHA · AI Skills

**A public collection of practical, portable AI skills.**

**Collection version:** 0.6.0 (beta). See [published releases](https://github.com/tahamoeini/skills/releases) for distribution status. Model activation and output quality have not been empirically measured across hosts.

The collection contains **55 independently installable beta skills** for research, evidence appraisal, writing, documents, Persian and RTL support, Iranian regional workflows, AI evaluation and acquisition, visual communication, safe file operations, product specification, software requirements, API integration, analytics, data quality, agent workflow architecture, AI security and privacy, research design review, book development, and thesis-defense planning.

> **TAHA GENERATED** — authored and maintained by Taha. AI assistance may be used; each package's status and evaluation limits are documented.

## Explore the collection

Browse the [skill catalog](skills/README.md). Each package lives under `skills/<skill-id>/` and contains a `SKILL.md` plus only the references, templates, scripts, assets, and designed evaluation cases it needs. Persian-language documentation is available in [README.fa.md](README.fa.md) and [docs/FA_GUIDE.md](docs/FA_GUIDE.md).

The repository includes a [static website catalog source](index.html). It reads the generated registry and collection version; use the [website guide](docs/WEBSITE.md) for local preview and publication status. The live deployment is not verified from this checkout.

The [routing guide](docs/SKILL_RELATIONSHIPS.md) and [capability matrix](docs/CAPABILITY-ROUTING.md) help you choose focused, integrated, generic, and specialist workflows. Start with one skill that covers the main deliverable. See the [architecture guide](docs/ARCHITECTURE.md).

For a guided starting point, choose a [role or goal path](docs/TASK-PATHS.md#guided-paths-by-goal). To maintain or evaluate the collection, see [catalog governance](docs/CATALOG-GOVERNANCE.md) and the [four-directory benchmark](docs/REFERENCE-BENCHMARKS.md).

## Give this repository to an AI agent

Ask the agent to read [AGENTS.md](AGENTS.md) and the [agent quickstart](docs/AGENT-QUICKSTART.md), pin a revision, shortlist relevant skills, fetch their actual SKILL.md and supporting resources, and apply the minimum sufficient set. Installation is optional and host-dependent. For Persian artifact creation or repair, start with multilingual-document-formatter-qa; Word has a dedicated specialist. Agents with only GitHub access can follow the registry without shell.

## Use a skill

1. Choose a package from [the catalog](skills/README.md).
2. Read its `SKILL.md`, bundled resource notes, dependencies, and compatibility limits.
3. Copy the complete skill folder into a directory supported by your agent.
4. Review scripts and permissions before running code. Bundled tools are opt-in and document their limits.
5. Treat evaluation scenarios as designed prompts unless a package documents that actual model evaluation occurred.

See [installation and packaging](docs/INSTALL.md), [host compatibility](docs/COMPATIBILITY.md), [evaluation and quality](docs/QUALITY.md), and [catalog governance](docs/CATALOG-GOVERNANCE.md). The [machine-readable registry](skills/REGISTRY.json) supports discovery; the generated checksums validate complete package contents. Curated routing terms, tags and relationships are maintained in [`skills/collection.json`](skills/collection.json).

## Quality, privacy, and safety

- Examples and workflows are written for general use; private records, personal identifiers, employer material, and local-machine paths are not part of the skill content.
- Scripts use conservative defaults where applicable. Review their scope and output before applying changes.
- Beta status does not imply production validation or compatibility with every agent platform.
- Skills, scripts, documentation, and examples are MIT licensed; the [branding assets](branding/README.md) are excluded. See [licensing status](docs/LICENSING-STATUS.md).

Run the [quality checks](docs/QUALITY.md) before contributing. CI includes cross-platform tests, Gitleaks scans of pushed changes, dependency auditing, and a narrow bidi-control check that preserves Persian ZWNJ. A manually dispatched validation run scans the full Git history. Read [Security](SECURITY.md), [Contributing](CONTRIBUTING.md), the [skill ID and deprecation policy](docs/DEPRECATION.md), [repository structure](docs/REPOSITORY_STRUCTURE.md), the [upstream review](docs/UPSTREAM-RESEARCH.md), and the [v0.6.0 verification report](docs/RELEASE-REPORT-0.6.0.md).

## Identity

---

**Maintainer:** Taha  
**Repository:** [github.com/tahamoeini/skills](https://github.com/tahamoeini/skills)

The maintainer's logo and signature variants are preserved in [branding](branding/README.md). Use them only for attribution and on backgrounds that keep the transparent white/yellow marks visible.
