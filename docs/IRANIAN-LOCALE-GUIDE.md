# Iranian locale resource profile

Regional conventions are opt-in and distinct from Persian language support. Confirm the user's target region, product context and source-system requirements.

## Data handling
Preserve original values and leading zeros. Record transformation provenance and keep normalized values in separate fields. Distinguish syntactic formatting, checksum, semantic validity, external verification and identity/ownership checks.

## Dates and times
Record calendar, timezone and locale explicitly. Verify year-boundary behavior and use a maintained, licensed conversion library or authoritative algorithm. Do not assume a date string identifies a timezone.

## Currency
Require an explicit unit and precision. Treat rial and toman as separate input/display units and never infer the unit from magnitude. Record the source, rate or conversion factor and date when converting.

## Phones, addresses and identifiers
Use current official or provider specifications for permitted characters, lengths and field semantics. Formatting does not establish assignment, existence or eligibility. Avoid exposing personal identifiers in logs and examples.

## Institutional and regulatory context
Verify current official sources for procedures, institutions, payment rails and obligations. Record authority, publication/effective dates, amendments and retrieval date. Separate law, official guidance, secondary reporting and interpretation.

## Unverified algorithms
This resource deliberately does not embed a national-ID checksum or account-generation algorithm. Add deterministic regional rules only after source, license, algorithm, edge cases and synthetic test vectors have been reviewed.
