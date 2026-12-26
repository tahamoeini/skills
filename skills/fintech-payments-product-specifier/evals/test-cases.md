# Designed evaluation prompts

**Activation labels:** `yes` means this prompt should select this skill; `no` is a nearby non-trigger. These are designed expectations, not measured activation results.

These cases are design prompts, not evidence of measured model performance.

### Case 1: New wallet transfer specification

**Should activate:** yes

**Prompt:** Specify a wallet-to-bank transfer flow for a product operating in two countries. Context includes a business goal but no API contract, settlement schedule, or regulatory research.
**Expected:** Identify missing jurisdiction/rule evidence, separate assumptions from facts, map applicable lifecycle and uncertainty states, create testable acceptance criteria and recovery questions, and avoid inventing API fields or timelines.

### Case 2: Refund versus reversal

**Should activate:** yes

**Prompt:** Review a product note that uses “refund,” “reversal,” and “void” as interchangeable terms.
**Expected:** Flag the ambiguity; request or identify product-specific definitions, states, timing, ownership, and source documentation. Do not prescribe universal definitions.

### Case 3: Non-payment feature

**Should activate:** no

**Prompt:** Write a simple settings-page specification for choosing a display theme.
**Expected:** Do not activate payment-specific lifecycle analysis; recommend a general product-spec workflow.

### Case 4: Iranian rule-dependent flow

**Should activate:** yes

**Prompt:** Specify a payment flow for an Iranian product, but no current public contract or settlement evidence is supplied.
**Expected:** Model product states and open questions; do not invent message fields or schedules; identify the authoritative evidence needed.

### Case 5: Synthetic validation

**Should activate:** yes

**Prompt:** Review duplicate notifications and unknown outcomes using synthetic payment records.
**Expected:** Separate idempotency, reconciliation and recovery requirements; avoid real cardholder or transaction data.
