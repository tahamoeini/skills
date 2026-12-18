# Skills

This repository contains **38 independently installable beta skills**. Generated from package metadata and the category/relationship definitions in the [catalog builder](../scripts/build_catalog.py).

Choose the smallest package that covers the main deliverable; related skills are optional. See [installation](../docs/INSTALL.md), [compatibility](../docs/COMPATIBILITY.md), and [routing relationships](../docs/SKILL_RELATIONSHIPS.md).

## Product and engineering

| Skill | When to use | Version |
|---|---|---|
| [product-management-and-specification](product-management-and-specification/SKILL.md) | Define or review industry-neutral product problems, strategy, PRDs, requirements, workflows, acceptance criteria, metrics, and rollout. For payment-specific lifecycle rules use the payment specialist. | 0.1.0 |
| [fintech-payments-product-specifier](fintech-payments-product-specifier/SKILL.md) | Specify financial transaction products: payment states, integrations, settlement, reconciliation, exceptions and controls. For non-payment products use product management and specification. | 0.1.2 |
| [business-analysis-and-requirements](business-analysis-and-requirements/SKILL.md) | Analyze business needs, stakeholder rules, processes and functional/non-functional requirements with traceability and acceptance. Use product management for product strategy and prioritization. | 0.1.0 |
| [software-requirements-specifier](software-requirements-specifier/SKILL.md) | Translate defined business or product requirements into engineering-ready system behavior, constraints, data and interfaces, acceptance and operational criteria. Do not invent implementation contracts. | 0.1.0 |
| [api-integration-contract-reviewer](api-integration-contract-reviewer/SKILL.md) | Review supplied API, event or messaging integration contracts for compatibility, semantics, auth, errors, retries, versioning and operational behavior. Requires actual contract evidence. | 0.1.0 |
| [product-analytics-and-experimentation](product-analytics-and-experimentation/SKILL.md) | Design or review product metrics, event taxonomy, funnels, cohorts, retention and experiments with uncertainty and causal limits. Use data QA for dataset reliability alone. | 0.1.0 |
| [data-quality-validation-auditor](data-quality-validation-auditor/SKILL.md) | Audit supplied datasets for schema, missingness, uniqueness, validity, consistency, lineage, freshness and fitness for an intended use. Report defects without silently repairing data. | 0.1.0 |
| [evidence-driven-technical-troubleshooter](evidence-driven-technical-troubleshooter/SKILL.md) | Diagnose an observed software, dependency, configuration or runtime failure with logs, competing hypotheses, and a reversible fix; use workflow failure analysis for cross-party incidents. | 0.2.3 |

## AI and workflows

| Skill | When to use | Version |
|---|---|---|
| [ai-model-workflow-benchmark-selector](ai-model-workflow-benchmark-selector/SKILL.md) | Use to choose or benchmark candidate AI models and runtimes on a representative workload; use troubleshooting for an observed regression. | 0.2.3 |
| [ai-model-evaluation-troubleshooter](ai-model-evaluation-troubleshooter/SKILL.md) | Use to diagnose an observed AI model or pipeline regression with controlled comparisons; use benchmarking alone for selecting a working model. | 0.2.3 |
| [ai-agent-workflow-architect](ai-agent-workflow-architect/SKILL.md) | Design agent workflows involving tools, context, memory, planning, permissions, observability and recovery. Verify host capabilities and distinguish architecture proposals from implemented behavior. | 0.1.0 |
| [ai-workflow-security-privacy-reviewer](ai-workflow-security-privacy-reviewer/SKILL.md) | Review AI workflows for defensive security, privacy, tool permissions, prompt injection, trust boundaries, credential handling and data exposure. Static review unless authorized for testing. | 0.1.0 |
| [complex-workflow-mapper](complex-workflow-mapper/SKILL.md) | Map business, service, organizational, data or human-AI workflows, including actors, handoffs, states, branches and exceptions; use incident analysis for an observed failure. | 0.2.3 |
| [workflow-failure-analysis](workflow-failure-analysis/SKILL.md) | Reconstruct an observed incident across process steps, systems, teams, queues, or providers; evaluate impact, containment, recovery and prevention. Not for diagram-only requests. | 0.2.3 |
| [experience-to-skill-extractor](experience-to-skill-extractor/SKILL.md) | Extract a portable Agent Skill from a repeatable workflow, execution trace or documented process, including decision rules, reusable resources and evaluation cases. Not for installing existing skills. | 0.2.3 |
| [project-skill-orchestrator](project-skill-orchestrator/SKILL.md) | Discover, recommend, install or apply task-relevant Agent Skills from the Taha registry or a user-specified source in a project. No installation for recommendation-only requests. | 0.1.3 |

## Research and evidence

| Skill | When to use | Version |
|---|---|---|
| [research-resource-discovery](research-resource-discovery/SKILL.md) | Find scholarly, technical, policy, legal and business evidence across relevant sources; deduplicate records and report provenance/coverage. Use appraisal for supplied evidence sets. | 0.3.3 |
| [evidence-synthesis-and-appraisal](evidence-synthesis-and-appraisal/SKILL.md) | Appraise and synthesize a supplied or retrieved evidence set against a question, including contradictions, bias and certainty; use discovery when sources have not been identified. | 0.2.3 |
| [research-design-methodology-auditor](research-design-methodology-auditor/SKILL.md) | Audit a study, thesis or proposal for alignment of question, theory, constructs, methods, evidence, analysis and claims; not source discovery or synthesis. | 0.1.2 |
| [reference-record-verifier](reference-record-verifier/SKILL.md) | Verify or repair bibliographic identity and metadata for papers, books, standards, laws, datasets, patents, reports and archival sources; not in-text citation matching. | 0.2.3 |
| [citation-consistency-auditor](citation-consistency-auditor/SKILL.md) | Match in-text, numbered, footnote or endnote citations to bibliography entries and flag missing, unused, ambiguous or inconsistent references; not metadata repair alone. | 0.2.3 |
| [reference-recovery-citation-auditor](reference-recovery-citation-auditor/SKILL.md) | Use for joint bibliographic identity repair and manuscript citation reconciliation; for metadata-only or citation-only work use the focused counterpart. | 0.2.3 |
| [evidence-driven-document-enricher](evidence-driven-document-enricher/SKILL.md) | Fill specific evidence gaps in an existing document, integrating verified findings while preserving scope; use the integrated research workflow for end-to-end revision. | 0.2.3 |
| [research-to-document-enricher](research-to-document-enricher/SKILL.md) | Use for end-to-end research-backed document revision: discovery, appraisal, verified references, citation reconciliation and edits. For targeted gap filling use the focused enricher. | 0.2.3 |

## Writing and documents

| Skill | When to use | Version |
|---|---|---|
| [book-manuscript-developmental-reviewer](book-manuscript-developmental-reviewer/SKILL.md) | Review book manuscripts developmentally: structure, argument or narrative, chapter order, continuity, pacing, voice, reader fit and revision priorities. Not for copyediting. | 0.1.2 |
| [manuscript-copy-and-line-editor](manuscript-copy-and-line-editor/SKILL.md) | Revise sentence-level clarity, grammar, style, consistency and prose flow in a supplied manuscript while preserving voice, meaning and factual claims. Use developmental review for structure. | 0.1.0 |
| [long-document-integrity-editor](long-document-integrity-editor/SKILL.md) | Edit or restructure long documents while preserving agreed content, styles, references and layout; use revision-integrity-manager when a formal baseline audit is required. | 0.2.3 |
| [document-diff-auditor](document-diff-auditor/SKILL.md) | Compare two existing document versions and report textual, structural or layout differences, additions/deletions and likely moves; use revision manager for editing plus audit. | 0.2.3 |
| [document-revision-integrity-manager](document-revision-integrity-manager/SKILL.md) | Edit a long document and formally audit the revised copy against a baseline with a change ledger, structure checks and rendering status; not comparison-only tasks. | 0.2.3 |
| [multilingual-document-formatter-qa](multilingual-document-formatter-qa/SKILL.md) | Audit and format multilingual documents for script direction, fonts, language, Unicode, structure and rendering. Use the Persian DOCX specialist for Persian-specific Word repairs. | 0.1.0 |
| [persian-document-formatter-qa](persian-document-formatter-qa/SKILL.md) | Audit or format Persian-first and Arabic/mixed RTL/LTR Word DOCX files: language, ZWNJ, numerals, punctuation, tables, headings and layout. اصلاح اسناد ورد فارسی. | 0.1.3 |

## Visual communication

| Skill | When to use | Version |
|---|---|---|
| [evidence-to-infographic](evidence-to-infographic/SKILL.md) | Turn approved facts or curated data into an infographic, visual explainer or poster with source links and accessible reading order; use integrated publication for unappraised evidence. | 0.2.3 |
| [evidence-to-visual-publication](evidence-to-visual-publication/SKILL.md) | Synthesize evidence and turn it into a public-facing visual or publication handoff with provenance and accessibility checks; use infographic for already approved content. | 0.2.3 |
| [presentation-architecture-and-storytelling](presentation-architecture-and-storytelling/SKILL.md) | Plan evidence-traceable presentations, executive briefings, technical talks or teaching slides with narrative, slide content, timing and speaker notes. Use the defense specialist for a thesis rubric. | 0.1.0 |
| [thesis-defense-presentation-planner](thesis-defense-presentation-planner/SKILL.md) | Plan thesis or dissertation defense slides from the thesis, institutional requirements and time limit, with traceable content, timing and speaker Q&A. Not general slide planning. | 0.1.2 |

## File automation

| Skill | When to use | Version |
|---|---|---|
| [safe-batch-text-replacement](safe-batch-text-replacement/SKILL.md) | Preview and apply exact case-sensitive replacements across supported UTF-8 text files, with explicit extension filters, scoped globs, backups and change counts. | 0.2.3 |
| [safe-file-batch-organizer](safe-file-batch-organizer/SKILL.md) | Plan and validate bulk file renames and moves; optionally execute reviewed same-filesystem plans with staged recovery. Not text editing or arbitrary deletion. | 0.2.3 |
| [safe-batch-file-text-automator](safe-batch-file-text-automator/SKILL.md) | Plan and coordinate mixed file moves, conversions and text replacement with preview, scoped execution, backups and recovery records; use focused tools for one operation type. | 0.2.3 |
