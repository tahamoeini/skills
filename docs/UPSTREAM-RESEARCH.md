# Upstream review and design notes

Reviewed on 17 December 2026. This is a sample of public skill repositories and specifications, not an exhaustive survey or an endorsement of every package.

The later review of the four reference directories supplied by the maintainer is recorded in [REFERENCE-BENCHMARKS.md](REFERENCE-BENCHMARKS.md), with the practices applied to this repository and the boundaries of the comparison.

## Sources reviewed

- [Agent Skills specification](https://agentskills.io/specification): package naming, frontmatter, portable directory structure, optional resources, and progressive disclosure.
- [Anthropic's public skills repository and skill-creator](https://github.com/anthropics/skills): practical guidance on clear triggers, focused workflows, references, scripts for deterministic tasks, security review, and realistic evaluation prompts.
- [Microsoft's public skills repository](https://github.com/microsoft/skills): examples of self-contained skill packaging and on-demand supporting material.
- [GitHub's awesome-copilot contribution guidance](https://github.com/github/awesome-copilot/blob/main/CONTRIBUTING.md): descriptions as the primary discovery interface, portable content, and safety review.
- [OpenAlex API documentation](https://help.openalex.org/api/), [Crossref REST API](https://www.crossref.org/documentation/retrieve-metadata/rest-api/), and [OpenAIRE Graph API](https://graph.openaire.eu/docs/apis/graph-api/): official discovery and metadata routes used as examples for the research discovery source map.

## Additional sampled repositories and guidance

- [Official Agent Skills authoring best practices](https://agentskills.io/skill-creation/best-practices): concise task procedures, progressive disclosure, and direct instructions for when supporting references should load.
- [Official description optimization guide](https://agentskills.io/skill-creation/optimizing-descriptions): descriptions should identify user intent and be checked against realistic trigger and non-trigger prompts.
- [Google's skill-reach](https://github.com/google/skill-reach): an open evaluation project focused on skill activation and overlap/collision measurement; treated as an example of a testing problem, not an endorsement of a particular toolchain.
- [Product-on-Purpose PM Skills](https://github.com/product-on-purpose/pm-skills) and [JPMorgan Payments PDP Skills](https://github.com/jpmorgan-payments/pdp-skills): examples of task-oriented product packages and payment lifecycle / integration guidance. Their organization and domain coverage informed the new generic payment specifier; no proprietary or repository-specific material was copied.
- [Editorial Skills](https://github.com/brycehamrick/editorial-skills) and [Narrative Skills manuscript review](https://github.com/bladecoder/narrative-skills): examples of separating structural/developmental diagnosis from sentence-level editing and tracking manuscript-wide patterns.
- [Academic research skills](https://github.com/jjfroehlich/agent-skills-for-academic-research) and [research-methodologist](https://github.com/sakkada-skills/research-methodologist): examples of scoped research-method review and actionable critique.
- [Academic presentation skill](https://github.com/Gabberflast/academic-pptx-skill) and [thesis-defense-pptx-skill](https://github.com/zouchenzhen/thesis-defense-pptx-skill): examples of content planning, institutional-template mapping, evidence traceability, timing, and rendered-slide QA. This collection's new package remains presentation planning only and does not assume a particular slide generator.

This is a time-bounded sample of public repositories. Repository content and license terms can change; consult current upstream files before adopting any package. The examples informed scope boundaries, handoff artifacts, traceability, and trigger evaluation. They were not copied wholesale.

## Applied changes

- Kept the original ten skills and upgraded their metadata/version and task boundaries.
- Added focused skills for resource discovery, evidence appraisal, metadata verification, citation reconciliation, text replacement, and file-plan review.
- Added integrated workflows for evidence-to-document revision, document revision plus integrity audit, evidence-to-visual publication, AI model evaluation plus troubleshooting, and workflow failure analysis.
- Added guarded helper scripts for text replacement and move-plan validation; each has documented limits and conservative behavior.
- Replaced the arbitrary eight-case contribution requirement with a small, task-specific 2–5 case guideline; scenarios are labeled as designed unless actually evaluated.
- Expanded the manifest and catalog; updated the collection validator to check skill names, descriptions, frontmatter, size, and optional evaluation format.
- Added four domain-focused skills with applicability boundaries, traceability artifacts, and designed positive/negative prompt cases. No execution scripts were added where the core task is interpretive and a CSV/Markdown template is enough.
- Repaired the Persian DOCX package's manifest entry point and synchronized current catalog counts.
- Preserved maintainer attribution and branding while keeping example content general and excluding employer-specific, local-machine, or personal records.

## Design limits

The public skill landscape changes continuously; this review only samples the sources above. External APIs, datasets, access policies, and rate limits may change. The repository does not claim exhaustive search coverage, production validation, or compatibility with every agent host. No third-party skill package was copied wholesale. The collection uses MIT for skills/scripts/docs and reserves the maintainer-provided branding assets; see [LICENSING-STATUS](LICENSING-STATUS.md).

## Repository-wide finalization review — 17 December 2026

- Rechecked all 27 `SKILL.md` files, activation descriptions, manifest metadata, evaluation prompts, and linked package resources. Shortened the longest and most overlapping descriptions and synchronized the manifest.
- Added a designed should-activate / should-not-activate expectation to every evaluation case. The expected labels are not measured activation rates; the official guidance recommends observing real invocation behavior across repeated prompts.
- Rechecked repository documentation for stale claims; marked the initial ten-skill import review as a historical snapshot and linked it to current security and licensing status. Updated contributor templates to request activation examples, boundaries, dependencies, and rights/privacy confirmation.
- Expanded the registry orchestrator to discover a specified registry's verified package layout rather than assuming every registry uses `skills/<id>/`. Added validation guidance and safe temporary-directory cleanup.
- Consolidated automated checks into collection-wide CI, including catalog/manifest validation, helper smoke checks, both existing unit suites, and Python compilation. GitHub Actions are pinned to verified release commits; Dependabot is configured to surface tagged action updates.
- Static checks of the reviewed text files found no employer names, personal contact data, local workstation paths, or credentials. A dedicated third-party secret-scanning service was not run; retain manual review for future releases.

## Follow-up usability audit

- The [Agent Skills authoring guide](https://agentskills.io/skill-creation/best-practices) recommends focused procedures, concrete defaults, reusable scripts for deterministic work, and references that are loaded only when relevant.
- The [description guide](https://agentskills.io/skill-creation/optimizing-descriptions) recommends describing user intent directly and evaluating both matches and near misses. This pass updated the trigger text and checked descriptions against neighboring package scope.
- Community discussions on [catalog size and overlapping triggers](https://www.reddit.com/r/claudeskills/comments/1yi9dxk/whats_the_practical_limit_to_the_number_of_skills/) and [description specificity](https://www.reddit.com/r/ClaudeCode/comments/1qwg1x7/deep_dive_why_your_claude_code_skills_activate_20/) informed the task guide and the narrower activation language. These reports describe individual setups. This collection follows the official naming and metadata specification and makes no activation-rate claim.


## Official-source refresh for v0.4.0 — 18 December 2026

These sources informed the deeper protocol, security and multilingual references. They are pointers for verification, not copied third-party skill content. Recheck the relevant edition when reviewing a live system.

- [OWASP GenAI LLM Top 10 2026](https://genai.owasp.org/top-10-for-llm-applications-2026/): current threat vocabulary for AI workflow review.
- [NIST AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework): NIST notes AI RMF 1.0 is being revised; record the version used and do not claim certification.
- [OpenAPI specifications](https://spec.openapis.org/oas/): the published index lists current OAS 3.2 editions; check the target service's declared version.
- [GraphQL specification releases](https://spec.graphql.org/): use a fixed edition when checking schema semantics.
- [gRPC deadline guidance](https://grpc.io/docs/guides/deadlines/): informs timeout/cancellation questions; verify behavior against the actual language/runtime.
