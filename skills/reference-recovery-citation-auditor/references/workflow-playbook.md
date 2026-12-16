# Reference Recovery & Citation Auditor: workflow playbook

## Purpose
Make bibliographies more accurate and auditable by verifying metadata against authoritative records and keeping unresolved information visible.

## Detailed operating notes

### 1. Preserve the supplied records
Keep an untouched copy of the original reference list. Assign each input record an ID so corrections can be traced.

### 2. Parse bibliographic fields
Extract authors, year, title, container or publisher, volume, issue, pages, DOI, URL, report number, and source type. Keep uncertain parses flagged.

### 3. Normalize for comparison
Normalize whitespace, punctuation variants, DOI prefixes, and URL formatting for matching. Preserve the original display text and original language.

### 4. Detect duplicates and near-duplicates
Use DOI, stable identifiers, and combinations of title, author, year, and source. Do not merge records solely because titles look similar. Retain edition and version distinctions.

### 5. Verify against authoritative records
Prefer the publisher, journal, DOI registry, official institution, standards body, or primary document. Use secondary indexes as discovery aids, not final authority when primary records exist.

### 6. Repair only supported fields
Correct metadata only when a reliable source supports the correction. Never infer an author, date, title, journal, page range, or DOI from a weak resemblance.

### 7. Classify verification status
Mark each record as verified, partially verified, corrected, duplicate, inaccessible, or unresolved. Record the source and date of verification.

### 8. Apply the requested citation style
Format verified metadata according to the requested edition. Keep style formatting separate from metadata verification; a correctly formatted false reference is still false.

### 9. Reconcile in-text citations
Match every in-text citation to a reference entry and every reference entry to its intended use. Report missing, unused, ambiguous, and mismatched citations.

### 10. Deliver a repair ledger
Provide the cleaned reference list, original-to-corrected mapping, duplicates, unresolved records, verification evidence, and any style decisions.


## Example
Input: a reference list with malformed links and duplicate entries. Output: a repaired style-consistent bibliography, a record-by-record verification ledger, and an unresolved list for sources that could not be confirmed.

## Operating discipline
- Keep the original inputs available for verification.
- Make assumptions explicit and distinguish them from observed facts.
- Prefer traceable intermediate artifacts over opaque transformations.
- Record unresolved questions rather than filling gaps with guesses.
- Adapt the workflow to the user's actual tools and constraints.
