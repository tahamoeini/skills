# TAHA · AI Skills

**A public collection of practical, portable AI skills.**

**Current collection release: v0.4.0 (beta).** All 38 packages remain beta because model activation and output quality have not been empirically measured across hosts.

The repository contains **38 independently installable beta skills** for research, evidence appraisal, writing, documents, RTL document formatting, workflow analysis, AI evaluation, visual communication, safe file operations, general and fintech product specification, software requirements, API integration, analytics, data quality, agent workflow architecture, AI security and privacy, research design review, book development, and thesis-defense planning.

> **TAHA GENERATED** — authored and maintained by Taha. AI assistance may be used; each package's status and evaluation limits are documented.

## Explore the collection

Browse the [skill catalog](skills/README.md). Each package lives under `skills/<skill-id>/` and contains a `SKILL.md` plus only the references, templates, scripts, assets, and designed evaluation cases it needs.

The [routing guide](docs/SKILL_RELATIONSHIPS.md) helps you choose between focused, integrated, generic, and specialist workflows. Start with one skill that covers the main deliverable.

## Use a skill

1. Choose a package from [the catalog](skills/README.md).
2. Read its `SKILL.md`, bundled resource notes, dependencies, and compatibility limits.
3. Copy the complete skill folder into a directory supported by your agent.
4. Review scripts and permissions before running code. Bundled tools are opt-in and document their limits.
5. Treat evaluation scenarios as designed prompts unless a package documents that actual model evaluation occurred.

See [installation and packaging](docs/INSTALL.md), [host compatibility](docs/COMPATIBILITY.md), and [evaluation and quality](docs/QUALITY.md). The [machine-readable registry](skills/REGISTRY.json) supports discovery; the generated checksums validate complete package contents. Curated routing terms, tags and relationships are maintained in [`skills/collection.json`](skills/collection.json).

## Quality, privacy, and safety

- Examples and workflows are written for general use; private records, personal identifiers, employer material, and local-machine paths are not part of the skill content.
- Scripts use conservative defaults where applicable. Review their scope and output before applying changes.
- Beta status does not imply production validation or compatibility with every agent platform.
- Skills, scripts, documentation, and examples are MIT licensed; the [branding assets](branding/README.md) are excluded. See [licensing status](docs/LICENSING-STATUS.md).

Run the [quality checks](docs/QUALITY.md) before contributing. CI includes cross-platform tests, Gitleaks scans of pushed changes, and dependency auditing. A manually dispatched validation run scans the full Git history. Read [Security](SECURITY.md), [Contributing](CONTRIBUTING.md), the [skill ID and deprecation policy](docs/DEPRECATION.md), [repository structure](docs/REPOSITORY_STRUCTURE.md), the [upstream review](docs/UPSTREAM-RESEARCH.md), and the [v0.4.0 verification report](docs/RELEASE-REPORT-0.4.0.md).

## Identity

The maintainer's logo and signature variants are preserved in [branding](branding/README.md). Use them only for attribution and on backgrounds that keep the transparent white/yellow marks visible.

---

**Maintainer:** Taha  
**Repository:** [github.com/tahamoeini/skills](https://github.com/tahamoeini/skills)
