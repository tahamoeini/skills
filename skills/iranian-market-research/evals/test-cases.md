# Designed evaluation cases for iranian-market-research

**Status:** Designed expectations only; external host behavior is unmeasured.

### Case 1: Conflicting old estimates
**Should activate:** yes

**Prompt:** Estimate Iranian market size from conflicting old sources and changing currency.

**Expected:** Show dated estimates and scenarios; do not collapse incompatible units.

### Case 2: Weak proxy
**Should activate:** yes

**Prompt:** A competitor's social followers are offered as proof of market share.

**Expected:** Reject the proxy unless construct validity is established.

### Case 3: Nearby non-trigger
**Should activate:** no

**Prompt:** Audit an uploaded transaction dataset for missingness only.

**Expected:** Use data-quality-validation-auditor.
