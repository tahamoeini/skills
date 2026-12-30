# Using the collection with only a repository URL

A model does not automatically acquire skills merely because a URL was provided. Its host must be able to read the repository, and installation/automatic activation varies by host. The following bootstrap also works for agents with only a GitHub connector or file-reading tools.

## Discover

1. Open the repository README and AGENTS.md, resolve the requested branch/tag to a commit, and use that revision consistently. Read `skills/REGISTRY.json` for IDs, descriptions, main file, tags, aliases, synonyms, tool terms, negative triggers and related skills. Paths in registry entries are relative to the `skills/` directory.
2. Search task intent in English or Persian, considering both the deliverable and operation. Do not search only by a product name: e.g. “PowerPoint Farsi proofing punctuation RTL” or “اصلاح راست‌چین علائم پاورپوینت”. Use the registry and [skill catalog](../skills/README.md) if no shell. With a checkout run:
   ```sh
   python scripts/find_skills.py --query "Persian PowerPoint proofing punctuation"
   python scripts/find_skills.py --query "RTL Persian slides"
   python scripts/find_skills.py --intent tool --query "VBA"
   python scripts/find_skills.py --list-categories
   ```
3. For each shortlisted candidate, fetch `skills/<skill-id>/SKILL.md` at the pinned revision. Verify entry point, input needs, scope and exclusions. If results are empty or broad, try shorter task terms, aliases, related skills and category; read relevant catalog descriptions and actual instructions instead of guessing. Do not silently substitute a related but unsuitable skill.
4. Choose a primary skill and optional complementary specialists. E.g. manuscript integrity editor for revision, multilingual formatter for Persian typography, Persian DOCX specialist for Word-specific problems, artifact acceptance auditor for final handoff. Do not install all skills by default.

## Apply, not merely install

- Read the selected SKILL.md and only relevant supporting files from its package. A connector-only agent can fetch these paths without git or Python. Follow [installation](INSTALL.md) only when the host supports it and user authorizes it; otherwise apply the instructions manually.
- Review scripts, dependencies, external calls and broad permissions before execution. Do not assume host-specific capabilities. Use audit-only when requested, work on copies, avoid overwrites, and ask for needed permissions.
- Complete the actual task, not just a list of skills. Check acceptance gates, compare the output against user requirements, record evidence, mode, selected IDs and commit. If a skill or resource is inaccessible, disclose the gap.
- The local task search also indexes actual SKILL.md instructions, without using evaluation prompts; tool search remains metadata-based. The registry is a curated lexical aid, not an automatic activation engine. All packages are beta; actual cross-host routing and outcome quality remain unmeasured.

## Common routes

For four complete bilingual entry-to-deliverable examples, including exclusions, handoffs and stop conditions, see [task-to-output paths](TASK-PATHS.md).

| Task | Primary | Optional complement |
|---|---|---|
| Persian formatting in Word | persian-document-formatter-qa | multilingual-document-formatter-qa, artifact-acceptance-auditor |
| Persian formatting in PowerPoint, spreadsheet, PDF, Google Docs, HTML or ODF | multilingual-document-formatter-qa | presentation-architecture-and-storytelling, artifact-acceptance-auditor |
| Persian spelling or editing | persian-language-editor | multilingual-document-formatter-qa for artifact formatting |
| Thesis defense | thesis-defense-presentation-planner | multilingual-document-formatter-qa, artifact-acceptance-auditor |
| Identify skills from a collection | project-skill-orchestrator | skill-security-auditor |
| Payment product requirements | fintech-payments-product-specifier | software-requirements-specifier, API contract reviewer |
