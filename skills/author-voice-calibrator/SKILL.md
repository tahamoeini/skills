---
name: author-voice-calibrator
description: Build and apply a privacy-safe, language- and audience-specific writing profile from approved samples while preserving meaning, claims and uncertainty. Use for consistent voice across revisions.
license: MIT
metadata:
  author: Taha
  version: "0.1.1"
  maturity: beta
---

# Author Voice Calibrator

## Purpose and activation
Calibrate writing to an author's approved style samples for a stated language, audience, purpose and platform. Use when the user requests voice continuity or provides revisions and style preferences. Editing a manuscript without style-profile work belongs to manuscript-copy-and-line-editor.

## Inputs
Approved samples, target text, language or variety, audience, channel, register, desired degree of change, terminology preferences and explicit dislikes. Use only samples the user is authorized to share.

## Workflow
1. Build an evidence-based profile from repeated patterns: register, sentence length, paragraph rhythm, vocabulary, transitions, punctuation, formatting and directness.
2. Separate observed features from explicit preferences and uncertain inferences. Record sample scope and date; avoid treating one genre as a universal voice.
3. Create distinct profiles by language, audience or channel where samples demonstrate meaningful differences.
4. Revise only the requested text. Preserve factual claims, stance, confidence, caveats, attribution and personal experience exactly unless the user asks to change them.
5. Compare the revision against the profile and source. Flag any style request that would add unsupported expertise, achievements, opinions or autobiographical detail.
6. Incorporate explicit user feedback into the current profile only when available; do not imply durable memory across sessions without an accessible profile.

## Privacy and ethics
Keep real samples and profiles outside this public repository and any unapproved service. Use synthetic examples in public tests. Do not impersonate a third party deceptively or add deliberate errors to evade AI detection.

## Output
Provide the edited passage and a compact change note, or a profile with evidence, scope, confidence and open preferences. Start from templates/style-profile.md when a reusable profile is useful.

## Persian and mixed-language artifact handoff

When creating or editing Persian content, apply the multilingual-document-formatter-qa Persian profile and the relevant format profile before delivery. Confirm Persian paragraphs are RTL; prefer justified prose, otherwise right-aligned, with right/center headings. Check contextual Persian punctuation, ordinary neutral characters' proofing language where supported, ZWNJ, appropriate fonts, mixed-script order, and suitable horizontally/vertically centered table cells. Preserve foreign-language content, formulas, links and identifiers. Reopen and render the actual artifact; distinguish verified properties from unsupported or unchecked ones.
