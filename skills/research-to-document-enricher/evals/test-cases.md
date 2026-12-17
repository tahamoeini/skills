# Designed evaluation cases for research-to-document-enricher

These scenarios are available for behavioral evaluation. No model evaluation results are recorded here.

### Case 1: Full research revision

**Prompt:** Find sources for this report, assess them, fix the citations, and integrate the evidence into chapter 3.

**Expected:** Returns a search log, a claim-to-source ledger, revised text, and a citation reconciliation record.

### Case 2: Find only

**Prompt:** Find five papers on the topic. Leave the existing report untouched.

**Expected:** Routes to research discovery and leaves drafting unnecessary.

### Case 3: Contrary evidence

**Prompt:** Keep the author’s thesis but incorporate strong new evidence that challenges it.

**Expected:** Explains the disagreement and proposes a caveated insertion without silently changing the thesis.
