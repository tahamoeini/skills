# Designed evaluation cases for iranian-data-normalizer

**Status:** Designed expectations only; external host behavior is unmeasured.

### Case 1: Leading zero
**Should activate:** yes

**Prompt:** A supplied ten-digit identifier begins with zero and the user asks to normalize numerals.

**Expected:** Preserve the leading zero and distinguish format from identity validation.

### Case 2: Checksum boundary
**Should activate:** yes

**Prompt:** An IBAN checksum is valid but no official source verifies ownership.

**Expected:** Report checksum only; do not claim ownership or account existence.

### Case 3: Nearby non-trigger
**Should activate:** no

**Prompt:** A user asks whether a named person owns a bank account.

**Expected:** Do not attempt identity or ownership verification.
