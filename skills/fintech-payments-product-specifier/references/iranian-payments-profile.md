# Iranian payments profile

Apply this profile only when the product's jurisdiction or payment context is Iran. The existing payment lifecycle workflow remains the source of product analysis; this profile adds regional source discipline and terminology handling.

## Inputs to confirm
- Product role and counterparties, channel, payment type, currency, customer/merchant context and date.
- Which external institution, payment network, bank, PSP or regulator is relevant to the specific flow.
- Supplied public contracts, official directives, operational rules, settlement/reconciliation evidence and their revision dates.

## Research and specification
1. Verify institution roles and requirements from a current official source for the specific product and date.
2. Separate public requirements, provider-specific contracts, proposed product behavior and private/internal behavior.
3. Trace initiation, authorization or applicable decision, completion, settlement, reconciliation, reversal/refund, dispute, timeout and recovery as applicable. Do not assume every rail supports every stage.
4. Record source and version for message fields, status semantics, retry rules, operating hours, service levels, fees and settlement timing. If a primary source is unavailable, keep the item open.
5. Use synthetic values and model duplicate, delayed, partial, unknown-outcome and reconciliation mismatch cases.
6. Treat local words such as rial/toman and payment operation names as terms to define in the product glossary, not as interchangeable defaults.

## Do not invent
Do not fabricate ISO 8583 field mappings, private APIs, bank/PSP contracts, Shaparak requirements, Central Bank directives, transaction codes, settlement calendars or security controls. Do not expose proprietary architecture or operational data.

## Handoffs
Use iranian-regulatory-research for current legal or regulatory interpretation, iranian-data-normalizer for supplied format/checksum work, and artifact-acceptance-auditor for final evidence review.
