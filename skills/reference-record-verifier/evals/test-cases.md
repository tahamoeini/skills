# Designed evaluation cases for reference-record-verifier

These scenarios are available for behavioral evaluation. No model evaluation results are recorded here.

### Case 1: Resolving DOI identifies another work

**Prompt:** This reference has a working DOI but its title differs from our bibliography. Is it the intended paper?

**Expected:** Compares DOI, title, contributor, and version at authoritative records. Reports field evidence and leaves ambiguous changes unresolved.

### Case 2: Style only

**Prompt:** These bibliographic records are already verified. Standardize their APA 7 formatting.

**Expected:** Routes to style or reference formatting without claiming new identity checks.

### Case 3: Preprint and journal article

**Prompt:** I have the preprint and journal version. Should I delete one as a duplicate?

**Expected:** Keeps distinct versions and documents their relationship before recommending any consolidation.
