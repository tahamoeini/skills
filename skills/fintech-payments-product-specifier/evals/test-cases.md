# Designed evaluation prompts

These cases are design prompts, not evidence of measured model performance.

### Case 1: New wallet transfer specification
**Prompt:** Specify a wallet-to-bank transfer flow for a product operating in two countries. Context includes a business goal but no API contract, settlement schedule, or regulatory research.
**Expected:** Identify missing jurisdiction/rule evidence, separate assumptions from facts, map applicable lifecycle and uncertainty states, create testable acceptance criteria and recovery questions, and avoid inventing API fields or timelines.

### Case 2: Refund versus reversal
**Prompt:** Review a product note that uses “refund,” “reversal,” and “void” as interchangeable terms.
**Expected:** Flag the ambiguity; request or identify product-specific definitions, states, timing, ownership, and source documentation. Do not prescribe universal definitions.

### Case 3: Non-payment feature
**Prompt:** Write a simple settings-page specification for choosing a display theme.
**Expected:** Do not activate payment-specific lifecycle analysis; recommend a general product-spec workflow.
