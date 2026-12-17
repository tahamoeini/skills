# Upstream review and design notes

Reviewed on 17 December 2026. This is a sample of public skill repositories and specifications, not an exhaustive survey or an endorsement of every package.

## Sources reviewed

- [Agent Skills specification](https://agentskills.io/specification): package naming, frontmatter, portable directory structure, optional resources, and progressive disclosure.
- [Anthropic's public skills repository and skill-creator](https://github.com/anthropics/skills): practical guidance on clear triggers, focused workflows, references, scripts for deterministic tasks, security review, and realistic evaluation prompts.
- [Microsoft's public skills repository](https://github.com/microsoft/skills): examples of self-contained skill packaging and on-demand supporting material.
- [GitHub's awesome-copilot contribution guidance](https://github.com/github/awesome-copilot/blob/main/CONTRIBUTING.md): descriptions as the primary discovery interface, portable content, and safety review.
- [OpenAlex API documentation](https://help.openalex.org/api/), [Crossref REST API](https://www.crossref.org/documentation/retrieve-metadata/rest-api/), and [OpenAIRE Graph API](https://graph.openaire.eu/docs/apis/graph-api/): official discovery and metadata routes used as examples for the research discovery source map.

## Applied changes

- Kept the original ten skills and upgraded their metadata/version and task boundaries.
- Added focused skills for resource discovery, evidence appraisal, metadata verification, citation reconciliation, text replacement, and file-plan review.
- Added integrated workflows for evidence-to-document revision, document revision plus integrity audit, evidence-to-visual publication, AI model evaluation plus troubleshooting, and workflow failure analysis.
- Added guarded helper scripts for text replacement and move-plan validation; each has documented limits and conservative behavior.
- Replaced the arbitrary eight-case contribution requirement with a small, task-specific 2–5 case guideline; scenarios are labeled as designed unless actually evaluated.
- Expanded the manifest and catalog; updated the collection validator to check skill names, descriptions, frontmatter, size, and optional evaluation format.
- Preserved maintainer attribution and branding while keeping example content general and excluding employer-specific, local-machine, or personal records.

## Design limits

The public skill landscape changes continuously; this review only samples the sources above. External APIs, datasets, access policies, and rate limits may change. The repository does not claim exhaustive search coverage, production validation, or compatibility with every agent host. No third-party skill package was copied wholesale. The collection uses MIT for skills/scripts/docs and reserves the maintainer-provided branding assets; see [LICENSING-STATUS](LICENSING-STATUS.md).

## Follow-up usability audit

- The [Agent Skills authoring guide](https://agentskills.io/skill-creation/best-practices) recommends focused procedures, concrete defaults, reusable scripts for deterministic work, and references that are loaded only when relevant.
- The [description guide](https://agentskills.io/skill-creation/optimizing-descriptions) recommends describing user intent directly and evaluating both matches and near misses. This pass updated the trigger text and checked descriptions against neighboring package scope.
- Community discussions on [catalog size and overlapping triggers](https://www.reddit.com/r/claudeskills/comments/1yi9dxk/whats_the_practical_limit_to_the_number_of_skills/) and [description specificity](https://www.reddit.com/r/ClaudeCode/comments/1qwg1x7/deep_dive_why_your_claude_code_skills_activate_20/) informed the task guide and the narrower activation language. These reports describe individual setups. This collection follows the official naming and metadata specification and makes no activation-rate claim.
