# Repository structure

```text
skills/<skill-id>/
  SKILL.md                 # Required entry point
  references/              # Detailed domain guidance, loaded when relevant
  scripts/                 # Deterministic utilities; document dependencies
  assets/                  # Schemas and static assets; no user-specific files
  templates/               # Reusable output/input templates
  evals/                   # Designed activation expectations and behavioral outcomes
  tests/                   # Executable tests for scripts and utilities

branding/                  # Collection identity assets
scripts/                   # Collection-level validation and packaging
docs/                      # Architecture and release documentation
.github/                   # CI and contribution templates
```

Only create directories that contain useful files. A skill should not depend on sibling skills unless that dependency is explicit, versioned, and optional where possible.
