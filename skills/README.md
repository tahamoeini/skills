# Skills

This repository contains **23 independently installable beta skills**. Copy a complete selected folder into the directory supported by your agent; tool access and script policies vary.

## Original skills

| Skill | Purpose |
|---|---|
| `ai-model-workflow-benchmark-selector` | Designs fair task-specific evaluations of AI models and workflows against quality, latency, cost, hardware, and operational constraints. |
| `complex-workflow-mapper` | Maps business, technical, operational, and personal processes into clear workflows, states, dependencies, exceptions, and handoffs. |
| `document-diff-auditor` | Compares text or extracted document versions and reports changes with traceable evidence. |
| `evidence-driven-document-enricher` | Finds evidence gaps in an existing document, researches targeted questions, and integrates verified findings while preserving argument and structure. |
| `evidence-driven-technical-troubleshooter` | Diagnoses software, system, configuration, and workflow failures through evidence collection, hypothesis testing, minimal changes, and regression checks. |
| `evidence-to-infographic` | Turns documents, research, datasets, and complex explanations into accurate, accessible infographic plans and production-ready visual briefs. |
| `experience-to-skill-extractor` | Turns a person's repeatable work process into a portable, documented, testable AI Agent Skill. |
| `long-document-integrity-editor` | Edits, restructures, and formats long reports, books, manuals, and manuscripts while preserving meaning, structure, and traceability. |
| `reference-recovery-citation-auditor` | Extracts, verifies, repairs, deduplicates, and formats references while checking citation consistency. |
| `safe-batch-file-text-automator` | Plans repeatable mixed batch file and text operations with dry runs, backups, validation, and rollback. |

## Focused skills

These retain the original packages while giving distinct stages tighter activation and outputs.

| Skill | Purpose |
|---|---|
| `research-resource-discovery` | Atlas Research: discovers academic, scientific, technical, policy, business, market, patent, book, dataset, and institutional resources across available search engines, public APIs, repositories, and connected tools; expands through citations and related works; records provenance, publication status, access, and verification limits. |
| `evidence-synthesis-and-appraisal` | Appraises and synthesizes retrieved research and primary sources into a traceable evidence matrix. |
| `reference-record-verifier` | Verifies bibliographic metadata against publisher, DOI registry, repository, or institutional records. |
| `citation-consistency-auditor` | Checks citation-to-reference coverage, uncited entries, mismatches, identifier links, and requested style rules. |
| `safe-batch-text-replacement` | Plans and performs bounded multi-file exact-text replacements with encoding checks, dry runs, backups, and rollback guidance. |
| `safe-file-batch-organizer` | Plans and validates bulk file renames, moves, folder organization, and safe archive extraction. |
| `persian-document-formatter-qa` | Audits and safely formats Persian, Arabic, and mixed RTL/LTR DOCX files; includes Unicode diagnostics, Word VBA helpers, and visual QA guidance. |

## Integrated workflows

Use these when the work spans several stages and a joined output is useful. They do not replace the standalone skills.

| Skill | Purpose |
|---|---|
| `research-to-document-enricher` | Runs a complete evidence-to-document workflow from scoped discovery and appraisal through verified citations and controlled revision. |
| `document-revision-integrity-manager` | Combines long-document editing with version comparison to plan, apply, and audit changes. |
| `evidence-to-visual-publication` | Turns verified evidence into an accurate infographic or visual explainer with claim-level source traceability. |
| `ai-model-evaluation-troubleshooter` | Combines task-specific AI model benchmarking with diagnosis of model, workflow, and runtime failures. |
| `workflow-failure-analysis` | Maps a real workflow and investigates where it breaks, linking evidence to states, handoffs, hypotheses, and recovery. |
| `project-skill-orchestrator` | Finds, selects, installs, and applies task-relevant skills from the curated registry inside the current project. |

## Repository notes

- See [MANIFEST.csv](MANIFEST.csv) for versions, maturity, and entry paths.
- See [repository structure](../docs/REPOSITORY_STRUCTURE.md), [upstream review](../docs/UPSTREAM-RESEARCH.md), and [license status](../docs/LICENSING-STATUS.md).
- Every evaluation prompt is labeled as designed unless results document actual evaluation.
- Scripts, references, and platform-specific requirements are documented in the relevant skill folder.
