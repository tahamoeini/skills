# Evidence and verification protocol

## Claim classes
Label statements as proposed, planned, assumed, implemented, tested, verified, approved, rejected, blocked or superseded when those distinctions affect a decision. Do not claim an execution result without a recorded run.

## Evidence record
For each material claim, keep:
- Claim or requirement ID and exact scope.
- Evidence type: source, artifact, command/test, measurement, rendering or human review.
- Source/artifact identity and revision, date, tool/version and method.
- Observed result, expected result, status and reviewer if applicable.
- Known limitations, uncertainty and untested conditions.

## Verification boundaries
- A generated file proves that bytes were written, not that the file is correct.
- A passing command proves only the assertions that command exercised.
- A checksum proves equality with the reference digest, not publisher authenticity.
- A schema check proves structure, not semantic quality.
- A model score is meaningful only for the declared objective, data and method.
- A document's XML structure does not establish rendered layout or accessibility.
- A citation record is not verified merely because metadata is present.

## Acceptance
Use explicit criteria and a suitable artifact profile. Mark mandatory criteria with missing evidence as blocked or failed. Separate automated checks, manual review and unavailable checks. Treat designed evaluation prompts as expectations, never as observed benchmark results.
