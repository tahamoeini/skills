# TAHA · AI Skills

**A growing collection of practical AI skills by Taha.**

This repository is the public home for AI skills I create, use, refine, and publish. It is designed to grow over time while keeping each skill independently understandable, installable, testable, and maintainable.

> **TAHA GENERATED** — authored and maintained by Taha. AI-assisted development may be used; each published skill should be reviewed, tested, and documented before release.

## What belongs here

- **Published skills** — stable, independently usable skills.
- **Experimental skills** — work in progress, clearly marked as experimental.
- **Retired skills** — preserved for history where appropriate, with status explained.
- **Shared tooling** — validation, packaging, security checks, and contribution utilities.

## Repository layout

```text
.
├── skills/                 # One directory per independently installable skill
├── .github/                # Issue templates, pull request template, workflows
├── branding/               # TAHA GENERATED identity assets and usage guidance
├── docs/                   # Architecture, routing, security, release guidance
├── scripts/                # Collection-level validation and packaging
├── LICENSE                 # Added only after an explicit license decision
├── SECURITY.md
├── CONTRIBUTING.md
├── CODE_OF_CONDUCT.md
└── README.md
```

Each skill lives in `skills/<skill-id>/` and should contain a specification-compliant `SKILL.md`, with optional `references/`, `scripts/`, `assets/`, `templates/`, and `evals/` directories as needed.

## Using a skill

1. Browse [the skills directory](skills/).
2. Read the selected skill's `SKILL.md` and its compatibility notes.
3. Install or copy that skill using the conventions of your agent platform.
4. Review permissions and dependencies before running scripts.
5. Run its documented checks and evaluate its output.

## Quality and safety principles

- No credentials, tokens, private keys, personal records, confidential employer material, or private correspondence.
- No real user data in examples, fixtures, logs, screenshots, or test artifacts.
- Use synthetic examples and placeholders.
- Least privilege, explicit destructive-operation safeguards, and recoverable workflows.
- No claim of testing unless the test was actually executed; report platform coverage and limitations.
- No license is implied until a license file is deliberately selected.

See [Security](SECURITY.md), [Contributing](CONTRIBUTING.md), and [Release process](docs/RELEASES.md).

## Attribution and visual identity

The **TAHA GENERATED** mark identifies this collection as authored and curated by Taha. It is a provenance mark, not a claim that every line was written without AI assistance. See [branding guidance](branding/README.md).

## Status

The repository is being initialized. Skills will be added as individually maintained packages after privacy review, compatibility checks, and validation. Experimental work must be labeled as such.

---

**Maintainer:** Taha  
**Repository:** [github.com/tahamoeini/skills](https://github.com/tahamoeini/skills)
