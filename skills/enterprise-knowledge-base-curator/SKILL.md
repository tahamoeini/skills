---
name: enterprise-knowledge-base-curator
description: "Turn an authorized, mixed-format organizational corpus into a traceable, maintainable knowledge base with coverage gaps, source status and update rules. Use for corpus-wide knowledge mapping, not a one-document summary or product specification."
license: MIT
metadata:
  author: Taha
  version: "0.1.0"
  maturity: beta
---

# Enterprise Knowledge Base Curator

## Start here

Inventory the supplied corpus before writing summaries. Confirm the intended audience, access boundary, scope, and whether outputs may be shared outside the source environment. A knowledge base is complete only against a stated scope and observable coverage criteria.

## Mission

Create a navigable and maintainable representation of organizational knowledge from documents, structured records, procedures, product artifacts, and evidence while preserving provenance, uncertainty, access limits, and change history.

## Use this skill when

- A large project or organization corpus needs a coverage map, taxonomy, index, or governed knowledge base.
- Related information is spread across mixed formats, teams, products, operational procedures, and revisions.
- The user needs to find missing topics, conflicting statements, stale material, or undocumented ownership across a source set.

## Do not use this skill when

- The request is to summarize one file; use a document summarization workflow.
- The user needs a payment feature spec; use `fintech-payments-product-specifier`.
- The corpus is not accessible or permission to use it is unknown. Do not infer content from file names.
- The request concerns only scholarly evidence appraisal; use `evidence-synthesis-and-appraisal`.

## Required inputs

Use the supplied scope, source collection, intended users, output destination, and any access or retention rules. Ask only when a missing permission, audience, or scope decision changes what may be read or published. Otherwise record the assumption and proceed with a bounded inventory.

## Workflow

1. **Set the coverage boundary.** Define the business area, user questions, date range, audiences, excluded areas, and completion criteria. Translate “complete” into topic, process, artifact, and evidence dimensions that can be checked.
2. **Record source access and authority.** For each source, capture stable ID or link, owner or issuing role if known, artifact type, revision/date, access class, authority for the claims it can support, and whether the content was actually inspected. A filename is discovery metadata, not evidence.
3. **Inventory without flattening.** Group sources by purpose and format: policies and standards, product or service descriptions, requirements and issue records, technical contracts and architecture, workflows and operations, data and reports, decisions and correspondence, training or presentations. Keep source-specific authority distinct.
4. **Build a topic and relationship map.** Identify domains, products, actors, systems, processes, states, interfaces, controls, metrics, and decisions only when supported by inspected content. Record aliases and dependencies without treating similar names as equivalent.
5. **Create traceable knowledge units.** Each definition, rule, process step, requirement, or decision must link to a precise source location and revision. Separate direct source statements, synthesis, inference, recommendation, and unresolved questions. Preserve important conditions and exceptions.
6. **Reconcile conflict and change.** Compare overlapping sources by authority, scope, effective date, revision, and owner. Do not silently choose a winner or merge incompatible variants. Mark superseded, unverified, stale, conflicting, and pending items with the reason and review trigger.
7. **Measure coverage.** Map each in-scope topic to one or more inspected sources and knowledge units. Report covered, partial, unsupported, inaccessible, and out-of-scope separately. Flag duplicate sources, missing links, orphan topics, and areas supported only by secondary or historical material.
8. **Design access-safe outputs.** Keep internal source content, personal data, customer records, credentials, and employer or client details inside their authorized boundary. For a public output, use generic process guidance only after a privacy and rights review; do not publish internal facts or source excerpts by default.
9. **Set maintenance rules.** Assign an owner or mark it unknown; specify source-of-truth, review cadence or trigger, version handling, archival behavior, and how changes propagate to dependent summaries and indexes.
10. **Deliver and audit.** Provide a scope statement, corpus register, coverage map, knowledge base or index, unresolved gaps and conflicts, change log, and next review triggers. Verify every included claim against its recorded source location and make limits visible.

## Deliverables

Choose what the user needs:

- Corpus register with inspected status, access class, revision, and authority.
- Topic coverage matrix and source-to-knowledge traceability map.
- Curated glossary, product or capability taxonomy, process map, or decision index.
- Conflict, freshness, ownership, and missing-evidence queue.
- Update protocol and a change log for subsequent corpus revisions.

Use [coverage register](templates/coverage-register.csv) as a starting point. It is a blank structure; do not populate a public repository with private corpus metadata.

## Quality gates

- Every coverage claim is bounded by a declared scope and an actually inspected-source inventory.
- Every substantive knowledge unit has a source locator and revision/date, or is explicitly labeled as synthesis, inference, proposal, or unresolved.
- Authority and recency are assessed for the claim type; newer does not automatically mean authoritative.
- Conflicts, exceptions, inaccessible material, stale sources, and unsupported topics remain visible.
- Duplicates and alternate versions are not counted as independent confirmation.
- The output respects source permissions and does not expose private records in public artifacts.
- A named owner, review trigger, or explicit ownership gap exists for maintained knowledge.

## Limits and handoffs

Do not call a corpus complete when folders are unlisted, contents were not inspected, source locations are missing, or the scope has no acceptance criteria. Do not turn internal business documentation into external regulatory truth. For payment lifecycle or requirements analysis, hand off verified source facts and open questions to `fintech-payments-product-specifier`; for evidence appraisal, use `evidence-synthesis-and-appraisal`; for document edits, use the relevant revision or acceptance skill.

## Evaluation

Designed activation cases are in [test-cases.md](evals/test-cases.md). They are hypotheses, not measured model results.
