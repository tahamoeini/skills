# Choose the right skill

Use [task-to-output paths](TASK-PATHS.md) for concrete multi-stage examples.

| Task | Start with | Add only when needed |
|---|---|---|
| Find, install and coordinate task skills | project-skill-orchestrator | verified-artifact-acquisition for package provenance; agent-state-and-handoff-manager for durable project state; artifact-acceptance-auditor for final acceptance |
| General product strategy or PRD | product-management-and-specification | fintech-payments-product-specifier for payment rails; product-analytics-and-experimentation for measurement |
| Business requirements | business-analysis-and-requirements | software-requirements-specifier for system behavior; api-integration-contract-reviewer for interface contracts |
| AI agent or multi-step workflow | ai-agent-workflow-architect | ai-workflow-security-privacy-reviewer for risk; complex-workflow-mapper for an existing flow |
| Research discovery | research-resource-discovery | evidence-synthesis-and-appraisal for evidence quality; reference-record-verifier for individual records |
| Scoped knowledge-base coverage | evidence-synthesis-and-appraisal | data-quality-validation-auditor for inventory-ledger structure and denominator checks |
| Citation recovery and consistency together | reference-recovery-citation-auditor | use a focused verifier/auditor instead if only one task is needed |
| Research-backed document revision | research-to-document-enricher | use evidence-driven-document-enricher for enrichment only |
| Document revision and change tracking | document-revision-integrity-manager | document-diff-auditor for comparison only; long-document-integrity-editor for preservation only |
| Manuscript | book-manuscript-developmental-reviewer | manuscript-copy-and-line-editor after structural decisions |
| Formatting | multilingual-document-formatter-qa | persian-document-formatter-qa for Persian Word/RTL tooling |
| Presentation | presentation-architecture-and-storytelling | thesis-defense-presentation-planner for academic defense |
| Visual publication | evidence-to-visual-publication | evidence-to-infographic when only infographic content is requested |
| Safe file automation | safe-batch-file-text-automator | focused replacement or organizer when only one operation is needed |
| Dataset or metrics | data-quality-validation-auditor | product-analytics-and-experimentation for hypotheses and designs |

The [registry](../skills/REGISTRY.json) includes directed relationship records. Specialization means optional domain depth, handoff means a distinct stage, integrated means an alternative that combines related workflows, and alternative means choose by objective. None is a required runtime dependency. Explicit user selection overrides automatic routing. Resolve ambiguity by examining the deliverable and relevant negative examples, not merely counting keywords.

## New Persian, Iranian and acceptance workflows

The expanded collection adds focused packages for Persian editing, localization, OCR/recovery, academic writing, translation and speech. Iranian research discovery is an opt-in profile in research-resource-discovery; Iranian payments is an opt-in profile in fintech-payments-product-specifier. Start from the user's main deliverable and add the [capability-routing matrix](CAPABILITY-ROUTING.md) specialists only when their checks are needed.

Use artifact-acceptance-auditor for a final evidence-based decision. It routes to artifact-specific profiles and does not replace the specialized authoring or formatting skill.
