---
name: iranian-data-normalizer
description: Normalize and syntactically validate supplied Iranian-format data with reversible provenance, preserving leading zeros and separating checksum, semantic and identity checks.
license: MIT
metadata:
  author: Taha
  version: "0.1.1"
  maturity: beta
---

# Iranian Data Normalizer

## Purpose and activation
Normalize explicitly identified Persian/Arabic digits and Persian character variants, and review Iranian phone, postal, identifier, card, IBAN, date and currency fields. Use only an authoritative, current format specification for region-specific lengths or rules.

## Workflow
1. Identify field type, source system, intended use, current authoritative specification, locale and accepted input variants.
2. Preserve the original value. Normalize into a separate field and record transform, algorithm/version, timestamp and source reference.
3. Convert Persian and Arabic digits only when the target system requires a selected digit set. Preserve leading zeros.
4. Normalize Persian yeh/kaf only in human-language Persian text, never automatically in codes, URLs, legal names or identifiers.
5. For phones, postal codes and national identifiers, distinguish character/length format from assignment, ownership or current validity.
6. For cards and IBANs, record format and checksum results separately. A checksum cannot establish issuer, account existence, ownership or authorization.
7. Require an explicit currency unit before converting rial/toman amounts. Never infer a unit from magnitude or context.
8. Convert Solar Hijri dates only with a verified library or authoritative implementation; report calendar and timezone assumptions.
9. Return accepted, rejected or ambiguous records with reasons. Do not silently coerce invalid values.

## Deterministic helper
The bundled scripts/persian_text_normalizer.py performs limited character and digit transformations and checksum helpers. It does not validate identity, account status, institution assignment or current validity. For example, pipe approved prose through it with an explicit digit policy; do not use it to rewrite codes or identifiers.

## Privacy
Use synthetic fixtures. Avoid logging real national identifiers, card numbers, account data or phone numbers. Mask values in reports and retain the source securely.

## Acceptance
Test Persian/Arabic/Latin numeral variants, leading zeros, ZWNJ preservation, ambiguous currency, invalid lengths, checksum failure and source provenance.
