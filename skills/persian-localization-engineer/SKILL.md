---
name: persian-localization-engineer
description: Design and QA Persian localization for software and digital products, including RTL, bidirectional content, typography, search, accessibility and configurable Iranian locale behavior.
license: MIT
metadata:
  author: Taha
  version: "0.1.1"
  maturity: beta
---

# Persian Localization Engineer

## Purpose and activation
Design or audit Persian localization in software, websites and digital products. Separate language/script handling from optional Iranian regional conventions. Do not assume that every Persian-speaking user is in Iran.

## Inputs
Product and platform, UI flows, supported languages and Persian varieties, target users/regions, design system, localization files, date/currency policies, assistive technology targets and release constraints.

## Workflow
1. Confirm internationalization boundaries: message catalogs, locale selection, content language, direction, font fallback and runtime support.
2. Review RTL using logical layout properties and appropriate paragraph, component and run direction. Right alignment does not establish RTL direction.
3. Test mixed Persian, Latin identifiers, URLs, punctuation, parentheses and numerals. Keep machine-readable tokens in stable directional isolation using platform-supported mechanisms.
4. Check typography, line height, truncation, responsive layout, direction-sensitive icons, direction-neutral icons, tables, forms and validation messages.
5. Test Persian search and sorting with explicit supported equivalence rules. Preserve original input and avoid broad Unicode rewriting.
6. Add regional profiles only when requested: calendar, time zone, currency display, telephone, addresses and institution terminology. Make rial/toman unit explicit and never infer an amount's unit.
7. Verify accessibility and screen-reader output with available tools. Test locale switching, persistence, fallback and regression paths.
8. Report platform, locale, device, test method, defects, reproduction and untested areas.

## Acceptance
Test both language and region separately. Include mixed-direction transaction identifiers, calendar year boundaries, mirrored navigation controls, unmirrored media controls, search variants and accessibility. Conversion correctness requires a verified locale library or authoritative algorithm.

## Limits
Do not transform account IDs, URLs, source code or numbers through general bidi or character normalization. Record renderer and assistive technology limits.

## Persian and mixed-language artifact handoff

When creating or editing Persian content, apply the multilingual-document-formatter-qa Persian profile and the relevant format profile before delivery. Confirm Persian paragraphs are RTL; prefer justified prose, otherwise right-aligned, with right/center headings. Check contextual Persian punctuation, ordinary neutral characters' proofing language where supported, ZWNJ, appropriate fonts, mixed-script order, and suitable horizontally/vertically centered table cells. Preserve foreign-language content, formulas, links and identifiers. Reopen and render the actual artifact; distinguish verified properties from unsupported or unchecked ones.
