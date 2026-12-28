---
name: fintech-payments-product-specifier
description: "Specify financial transaction products: payment states, integrations, settlement, reconciliation, exceptions and controls. For non-payment products use product management and specification."
license: MIT
metadata:
  author: Taha
  version: "0.1.4"
  maturity: beta
---

# Fintech Payments Product Specifier

## Start here

Identify the payment service, actors, jurisdictions, payment methods, and requested decision or artifact. Separate confirmed facts from proposals. If a legal, network, scheme, or regulatory rule is material, verify it with a current authoritative source for the relevant jurisdiction.

## Mission

Turn a payment-product problem into an implementable, testable specification that connects customer and merchant outcomes to transaction behavior, operational controls, and measurable acceptance criteria.

## Use this skill when

- Defining or reviewing a payment, wallet, acquiring, issuing, gateway, switch, payout, settlement, reconciliation, or merchant-integration capability.
- Mapping a transaction lifecycle, exception path, refund/reversal rule, service boundary, or product requirement.
- Translating business or user needs into payment-specific requirements and acceptance criteria.

For a general product feature without financial transaction behavior, use product-management-and-specification.

## Boundaries

- Do not assume a payment rail, message schema, status, settlement schedule, authorization model, service-level target, or legal obligation. Label unknowns and ask only when they materially affect design.
- Treat rules as jurisdiction-, scheme-, provider-, product-, and date-dependent. Cite the controlling first-party documentation when accessible; otherwise mark the item for verification.
- Do not expose cardholder data, authentication secrets, credentials, or real transaction identifiers in examples or outputs. Use synthetic values.
- This is product analysis, not legal, compliance, security certification, or scheme approval.
- Avoid prescribing a specific architecture or vendor unless the user asks and provides enough context.

## Required inputs

Use available context first. Record what is known about:
- User, merchant, operator, institution, platform, provider, and other actors.
- Product goal, users affected, problem evidence, scope, out-of-scope items, and success measure.
- Countries or regions, currencies, payment methods, channels, counterparties, and governing rule sources.
- Existing lifecycle states, interfaces, operational procedures, dependencies, and constraints.
- Required document format, delivery stage, and target readers.

If these inputs are missing, proceed with a clearly marked assumption list unless a missing item changes the design or safety outcome.

## Workflow

1. **Frame the problem.** State the target user and business outcome, the observed need, evidence quality, scope, exclusions, and measurable objective.
2. **Set boundaries.** Identify initiating channel, product owner, transaction parties, system boundaries, external dependencies, jurisdiction, and point where responsibility transfers.
3. **Map the lifecycle.** Include only applicable stages, such as intent/initiation, validation, authentication, authorization, capture or completion, clearing, settlement, reconciliation, cancellation/void, reversal, refund, dispute, and expiry. Distinguish similar but non-equivalent operations.
4. **Model states and transitions.** For each state, define entry condition, allowed next states, terminal behavior, actor, and source of truth. Include pending, rejected, timed-out, duplicated, partially completed, and unknown-outcome cases where relevant.
5. **Specify interfaces and idempotency.** Document only known contracts. Mark proposed fields or behavior as proposals. Cover correlation identifiers, duplicate requests, retry safety, timeout handling, ordering, and versioning as open requirements where the contract is unknown.
6. **Design exceptions and recovery.** Trace response paths for provider unavailability, delayed responses, duplicate notifications, mismatched records, partial service failure, customer cancellation, and manual review. State who investigates, what evidence is retained, and how the product reaches a safe final state.
7. **Cover controls and operations.** Consider fraud and abuse, authentication, privacy/data minimization, access control, audit trail, reconciliation, support, monitoring, alerts, incident handling, capacity, availability, and recovery. Mark applicability and ownership; do not claim regulatory compliance from this checklist.
8. **Write requirements and acceptance criteria.** Use uniquely identifiable, testable requirements. Include normal, boundary, failure, retry, and recovery scenarios. Make source and priority traceable.
9. **State measures and rollout.** Define baseline and target only when supplied or measurable; include guardrails, operational owner, migration/rollout approach, rollback or containment conditions, and post-launch review.
10. **Review and resolve gaps.** Cross-check the flow, requirements, risks, controls, metrics, and acceptance criteria. List unresolved decisions with owner and decision date if known.

## Deliverables

Choose the smallest set that answers the request. Common outputs:
- Product brief or PRD with context, goals, non-goals, scope, users, assumptions, and dependencies.
- Actor/system boundary map and transaction sequence or state diagram.
- Requirement and acceptance-criteria table.
- Exception, risk/control, operational ownership, and recovery matrix.
- Metrics and rollout plan.
- Open questions and verification sources.

Use the templates below for a structured handoff or applicability check.

## Practical decision rules

For general product discovery, strategy, prioritization and non-payment specifications use product-management-and-specification. This standalone specialist adds financial lifecycle vocabulary, reconciliation and settlement ownership, duplicate financial effects, disputes, and rule verification. Treat product and rail/provider terminology as product-specific; no universal scheme rules.

## Quality gates

- Every key requirement traces to a user/business need, source, risk, or explicit design decision.
- State transitions and handoffs have a defined owner or a visible unresolved item.
- Reversals, refunds, voids, retries, and duplicate handling are distinguished and defined where applicable.
- No unsupported protocol fields, standards, rules, timelines, or compliance claims appear.
- Metrics are measurable and guardrails do not hide customer or operational harm.
- Acceptance criteria include a normal path and material failure/recovery paths.
- Assumptions, verified facts, proposals, and open questions are visibly different.

## Limits and escalation

Stop short of finalizing rule-dependent requirements if authoritative evidence is unavailable; return the precise question, source to verify, and design impact. Escalate legal interpretation, compliance decisions, security sign-off, risk appetite, and scheme/provider approval to the accountable human or authority.

## Supporting resources

- [Product specification template](templates/product-spec.md)
- [Payment lifecycle checklist](templates/lifecycle-checklist.md)
- [Designed evaluation prompts](evals/test-cases.md)
- [Iranian payments profile](references/iranian-payments-profile.md)

No external API or executable script is required for the core analysis. Use a diagrammer, spreadsheet, or repository tools only when the requested output benefits from them.

## Persian and mixed-language artifact handoff

When creating or editing Persian content, apply the multilingual-document-formatter-qa Persian profile and the relevant format profile before delivery. Confirm Persian paragraphs are RTL; prefer justified prose, otherwise right-aligned, with right/center headings. Check contextual Persian punctuation, ordinary neutral characters' proofing language where supported, ZWNJ, appropriate fonts, mixed-script order, and suitable horizontally/vertically centered table cells. Preserve foreign-language content, formulas, links and identifiers. Reopen and render the actual artifact; distinguish verified properties from unsupported or unchecked ones.
