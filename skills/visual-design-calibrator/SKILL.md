---
name: visual-design-calibrator
description: Extract explicit design preferences and cautiously inferred visual patterns from approved references, then check consistency across project artifacts. Use for brand or project-level visual calibration.
license: MIT
metadata:
  author: Taha
  version: "0.1.1"
  maturity: beta
---

# Visual Design Calibrator

## Purpose and activation
Turn approved visual references and explicit feedback into a scoped project design profile. Use when a user wants continuity across screens, slides, reports or campaign assets. For an evidence poster, use evidence-to-visual-publication.

## Inputs
Approved references, target artifact, project and audience, channel, accessibility requirements, brand assets and rights, explicit preferences, and which decisions may be changed.

## Workflow
1. Inventory the references and record provenance, owner, date, permitted use and scope. Do not infer reuse rights from visibility.
2. Extract observable tokens: color values, typography roles, spacing, grid, hierarchy, component shapes, imagery, icon treatment and interaction states.
3. Separate explicit user-approved preferences from inferred patterns. Mark confidence and cite the reference or feedback behind each token.
4. Create project-specific tokens and examples; avoid imposing a global aesthetic on unrelated projects.
5. Compare the target artifact against the profile at the appropriate rendering size and platform. Include contrast, focus, readable type, non-color cues and responsive behavior when applicable.
6. Report mismatches with severity, rationale and smallest correction. Preserve content and accessibility requirements while proposing aesthetic changes.
7. Record accepted decisions and update the profile only with explicit approval.

## Output
Use templates/design-profile.md for a reusable profile, or deliver a token table, reference ledger, consistency findings and rationale.

## Limits
Do not copy proprietary assets, trade dress or a living designer's distinctive work without rights. A palette inferred from a screenshot is approximate; name the source resolution and uncertainty.

## Persian and mixed-language artifact handoff

When creating or editing Persian content, apply the multilingual-document-formatter-qa Persian profile and the relevant format profile before delivery. Confirm Persian paragraphs are RTL; prefer justified prose, otherwise right-aligned, with right/center headings. Check contextual Persian punctuation, ordinary neutral characters' proofing language where supported, ZWNJ, appropriate fonts, mixed-script order, and suitable horizontally/vertically centered table cells. Preserve foreign-language content, formulas, links and identifiers. Reopen and render the actual artifact; distinguish verified properties from unsupported or unchecked ones.
