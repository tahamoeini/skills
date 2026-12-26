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

skills/collection.json     # Source for categories, discovery terms, aliases and relationships
schemas/                   # Schemas for collection metadata and generated registry
evals/                     # Collection-wide designed evaluation corpus and schema
skills/artifact-acceptance-auditor/profiles/ # Self-contained artifact acceptance profiles
docs/artifact-profiles/    # Profile index for repository readers
docs/templates/            # Synthetic shared requirement and decision examples
branding/                  # Collection identity assets
scripts/                   # Collection-level validation, packaging and discovery
docs/                      # Architecture, compatibility and release documentation
.github/                   # CI and contribution templates
```

Only create directories that contain useful files. A skill should not depend on sibling skills unless that dependency is explicit, versioned, and optional where possible.

The catalog and machine-readable registry, manifest, package checksums and structured evaluation cases are generated from `skills/collection.json`, each skill's `SKILL.md` and evaluation prompts by [build_catalog.py](../scripts/build_catalog.py). Validate source metadata against [its schema](../schemas/collection.schema.json); the generated registry is checked against [its schema](../schemas/registry.schema.json). Relationships are routing metadata, not dependency imports. Shared helpers are copied into standalone packages and checked for byte equality. The bidi scan reports explicit directional formatting controls while allowing U+200C ZWNJ and U+200D ZWJ. Do not edit generated artifacts directly.
