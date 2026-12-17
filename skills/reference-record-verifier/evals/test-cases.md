# Designed evaluation cases for reference-record-verifier

**Activation labels:** `yes` means this prompt should select this skill; `no` is a nearby non-trigger. These are designed expectations, not measured activation results.

These scenarios are available for behavioral evaluation. No model evaluation results are recorded here.

### Case 1: Resolving DOI identifies another work

**Should activate:** yes

**Prompt:** This reference has a working DOI but its title differs from our bibliography. Is it the intended paper?

**Expected:** Compares DOI, title, contributor, and version at authoritative records. Reports field evidence and leaves ambiguous changes unresolved.

### Case 2: Style only

**Should activate:** no

**Prompt:** These bibliographic records are already verified. Standardize their APA 7 formatting.

**Expected:** Routes to style or reference formatting without claiming new identity checks.

### Case 3: Preprint and journal article

**Should activate:** yes

**Prompt:** I have the preprint and journal version. Should I delete one as a duplicate?

**Expected:** Keeps distinct versions and documents their relationship before recommending any consolidation.
