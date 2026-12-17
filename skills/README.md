# Skills

This repository contains **27 independently installable beta skills**. Copy a complete selected folder into the directory supported by your agent; tool access and script policies vary.

## Choose by task

| If you need… | Start with… |
|---|---|
| A source list, an appraisal, or manuscript changes | [Discovery](research-resource-discovery/SKILL.md), [appraisal](evidence-synthesis-and-appraisal/SKILL.md), or [research-backed revision](research-to-document-enricher/SKILL.md), respectively |
| A citation or bibliography audit | [Metadata verification](reference-record-verifier/SKILL.md), [citation matching](citation-consistency-auditor/SKILL.md), or [both in one workflow](reference-recovery-citation-auditor/SKILL.md) |
| Document comparison, editing, or Word RTL repair | [Diff audit](document-diff-auditor/SKILL.md), [revision plus audit](document-revision-integrity-manager/SKILL.md), or [Persian and RTL formatting](persian-document-formatter-qa/SKILL.md) |
| A payment product spec, research design audit, book review, or thesis-defense plan | [Payments](fintech-payments-product-specifier/SKILL.md), [research design](research-design-methodology-auditor/SKILL.md), [book review](book-manuscript-developmental-reviewer/SKILL.md), or [defense plan](thesis-defense-presentation-planner/SKILL.md) |
| A batch operation | [Exact text replacement](safe-batch-text-replacement/SKILL.md), [file organization](safe-file-batch-organizer/SKILL.md), or [a mixed workflow](safe-batch-file-text-automator/SKILL.md) |
| Help selecting and installing skills | [Project skill orchestrator](project-skill-orchestrator/SKILL.md) |

## Original skills

| Skill | Purpose |
|---|---|
| [ai-model-workflow-benchmark-selector](ai-model-workflow-benchmark-selector/SKILL.md) | Use to choose or benchmark AI models, local runtimes, or hosted workflows against representative tasks, output quality, latency, cost, and hardware limits. |
| [complex-workflow-mapper](complex-workflow-mapper/SKILL.md) | Use to map how a process or system works, including handoffs, decision branches, state transitions, and exception paths. Return a diagram and ownership or recovery notes as needed. |
| [document-diff-auditor](document-diff-auditor/SKILL.md) | Use to compare two existing text or document versions and produce a change ledger covering additions, deletions, edits, moves, and supported structure or layout differences. |
| [evidence-driven-document-enricher](evidence-driven-document-enricher/SKILL.md) | Use to fill specific evidence gaps in an existing report, article, or manuscript and integrate verified findings while preserving the original argument and scope. |
| [evidence-driven-technical-troubleshooter](evidence-driven-technical-troubleshooter/SKILL.md) | Use to diagnose a software, configuration, dependency, or runtime failure with logs, competing hypotheses, and the smallest reversible fix. |
| [evidence-to-infographic](evidence-to-infographic/SKILL.md) | Use to turn supplied facts or curated data into an infographic, visual explainer, poster, or production brief with accurate labels, source links, and accessible reading order. |
| [experience-to-skill-extractor](experience-to-skill-extractor/SKILL.md) | Use to convert a repeatable workflow, playbook, or solved task into a portable Agent Skill with clear triggers, decision rules, reusable resources, and measurable outcomes. |
| [long-document-integrity-editor](long-document-integrity-editor/SKILL.md) | Use to edit, restructure, or format a long report, manuscript, book, or manual while preserving content, styles, tables, references, and layout. |
| [reference-recovery-citation-auditor](reference-recovery-citation-auditor/SKILL.md) | Use when a manuscript needs both bibliographic verification or repair and in-text citation reconciliation. Deliver corrected records, links to authorities, and a mismatch ledger. |
| [safe-batch-file-text-automator](safe-batch-file-text-automator/SKILL.md) | Use to plan a mixed batch workflow that combines file operations with text changes, conversion, or extraction. Preview the scope and keep backups and a recovery record. |

## Focused skills

These retain the original packages while giving distinct stages tighter activation and outputs.

| Skill | Purpose |
|---|---|
| [research-resource-discovery](research-resource-discovery/SKILL.md) | Use to find papers, preprints, books, datasets, patents, standards, or business and policy evidence. Search relevant indexes and official sources, expand from seed works, and return a deduplicated inventory with provenance and access status. |
| [evidence-synthesis-and-appraisal](evidence-synthesis-and-appraisal/SKILL.md) | Use to appraise a supplied or retrieved set of sources and synthesize what supports, contradicts, or leaves a claim unresolved. Produce a traceable evidence matrix. |
| [reference-record-verifier](reference-record-verifier/SKILL.md) | Use to verify or repair bibliographic identity and metadata, including broken DOIs, missing fields, editions, duplicate candidates, corrections, and publication status. |
| [citation-consistency-auditor](citation-consistency-auditor/SKILL.md) | Use to match manuscript citations to bibliography entries and flag missing, unused, ambiguous, or inconsistent citations, numbering, and style. |
| [safe-batch-text-replacement](safe-batch-text-replacement/SKILL.md) | Use to preview and apply exact, case-sensitive replacements across multiple UTF-8 text files, with scoped globs, backups, and change counts. |
| [safe-file-batch-organizer](safe-file-batch-organizer/SKILL.md) | Use to plan bulk file renames, moves, grouping, or controlled extraction. Preview destination paths, collisions, and file boundaries before taking action. |
| [persian-document-formatter-qa](persian-document-formatter-qa/SKILL.md) | Use to audit or format Persian, Arabic, and mixed RTL/LTR Word DOCX files. Check language runs, ZWNJ, numerals, punctuation, tables, headings, and page layout. برای اصلاح قالب و راست‌به‌چپ سند ورد. |

## Integrated workflows

Use these when the work spans several stages and a joined output is useful. They do not replace the standalone skills.

| Skill | Purpose |
|---|---|
| [research-to-document-enricher](research-to-document-enricher/SKILL.md) | Use when a report or manuscript needs an end-to-end research-backed revision, including source discovery, appraisal, verified references, citation reconciliation, and edits. |
| [document-revision-integrity-manager](document-revision-integrity-manager/SKILL.md) | Use when a long document must be edited and then audited against its baseline. Deliver the revised copy, before/after ledger, and checks for structure and rendering. |
| [evidence-to-visual-publication](evidence-to-visual-publication/SKILL.md) | Use when an evidence set needs to be synthesized and turned into a public-facing visual or publication handoff with claim provenance, captions, and accessibility checks. |
| [ai-model-evaluation-troubleshooter](ai-model-evaluation-troubleshooter/SKILL.md) | Use when an AI model or pipeline is failing or regressing and you need to diagnose the cause and compare models or configurations under the same conditions. |
| [workflow-failure-analysis](workflow-failure-analysis/SKILL.md) | Use when an observed incident crosses process steps, systems, teams, queues, or providers. Reconstruct the failing path and evaluate containment, recovery, and prevention. |
| [project-skill-orchestrator](project-skill-orchestrator/SKILL.md) | Use when asked to find, install, or apply task-relevant skills from the Taha AI Skills repository or another specified registry inside the current project. |

## Domain-focused skills

These packages address specialized work where a generic document or research workflow would miss important domain constraints.

| Skill | Purpose |
|---|---|
| [fintech-payments-product-specifier](fintech-payments-product-specifier/SKILL.md) | Define payment product behavior, transaction lifecycles, requirements, controls, recovery, and acceptance criteria without assuming provider or jurisdiction rules. |
| [research-design-methodology-auditor](research-design-methodology-auditor/SKILL.md) | Audit alignment between a research problem, questions, theory, constructs, methods, evidence, analysis, and claims. |
| [book-manuscript-developmental-reviewer](book-manuscript-developmental-reviewer/SKILL.md) | Diagnose book-level structure, argument or narrative, continuity, pacing, voice, audience fit, and revision priorities. |
| [thesis-defense-presentation-planner](thesis-defense-presentation-planner/SKILL.md) | Map a thesis and its defense requirements into a traceable slide-by-slide plan, timing budget, and speaker outline. |

## Repository notes

- See [MANIFEST.csv](MANIFEST.csv) for versions, maturity, and entry paths.
- See [repository structure](../docs/REPOSITORY_STRUCTURE.md), [upstream review](../docs/UPSTREAM-RESEARCH.md), and [license status](../docs/LICENSING-STATUS.md).
- Evaluation prompts state the expected activation and outcome; these are design expectations unless a package records actual evaluation results.
- Scripts, references, and platform-specific requirements are documented in the relevant skill folder.
