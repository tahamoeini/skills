# Designed evaluation cases for citation-consistency-auditor

**Activation labels:** `yes` means this prompt should select this skill; `no` is a nearby non-trigger. These are designed expectations, not measured activation results.

These scenarios are available for behavioral evaluation. No model evaluation results are recorded here.

### Case 1: Ambiguous year suffixes

**Should activate:** yes

**Prompt:** My manuscript cites Lee (2024). The bibliography contains two papers by Lee in 2024. Audit all citations.

**Expected:** Gives both candidates and the locations, flags the ambiguity, and preserves both records.

### Case 2: Metadata-only repair

**Should activate:** no

**Prompt:** These three DOI links are broken. Find the correct metadata. I have no manuscript.

**Expected:** Routes to record verification.

### Case 3: Citations outside body text

**Should activate:** yes

**Prompt:** Check APA 7 citations, including captions and footnotes, but preserve my draft.

**Expected:** Includes the available captions and footnotes, reports missing and unused entries, and records the inspected scope.
