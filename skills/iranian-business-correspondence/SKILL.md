---
name: iranian-business-correspondence
description: Draft or review natural, respectful Persian professional correspondence for Iranian organizational contexts without inventing authority, approval, legal duties or institutional facts.
license: MIT
metadata:
  author: Taha
  version: "0.1.1"
  maturity: beta
---

# Iranian Business Correspondence

## Purpose and activation
Prepare a Persian business letter, email, request, response, follow-up or escalation for a specified Iranian organizational context. Use persian-language-editor for language QA and author-voice-calibrator when a style profile is supplied.

## Inputs
Sender and recipient roles, relationship, purpose, desired action, factual record, authority and approval status, channel, urgency, attachments, preferred register and any required institutional format.

## Workflow
1. Identify the communication goal, audience, relationship, channel and decision needed. Clarify who may authorize or sign it.
2. Build a factual outline: context, request or position, support, deadline if confirmed, response route and attachments.
3. Select a proportionate formal or semi-formal register. Use respectful direct phrasing and avoid inflated honorifics, obsolete bureaucracy and empty repetition.
4. Draft a clear subject/opening, concise body, explicit action, accurate closing and signature placeholders.
5. Verify names, titles, dates, document numbers, commitments, legal claims and approvals against supplied evidence. Use placeholders for unknown details.
6. Review tone for respectful disagreement, escalation level and unintended commitment. Preserve the user's actual stance.
7. Return the draft and list any facts or authority that require confirmation.

## Editable Persian letters

When delivering a Word or Google Docs letter (not just a plain-text draft), apply [the Persian document contract](../../docs/PERSIAN-DOCUMENT-ACCEPTANCE.md): RTL Persian body; justified prose by default with right/center address, date, signature or heading as appropriate; never left-aligned Persian text. For Word, assign Persian language to spaces and punctuation adjoining Persian text while preserving English names/identifiers, then verify saved styling and rendered output.

## Limits
Never invent institutional position, approval, delegated authority, document number, legal obligation or past communication. Do not add threats or commitments the user did not provide.

## Persian and mixed-language artifact handoff

When creating or editing Persian content, apply the multilingual-document-formatter-qa Persian profile and the relevant format profile before delivery. Confirm Persian paragraphs are RTL; prefer justified prose, otherwise right-aligned, with right/center headings. Check contextual Persian punctuation, ordinary neutral characters' proofing language where supported, ZWNJ, appropriate fonts, mixed-script order, and suitable horizontally/vertically centered table cells. Preserve foreign-language content, formulas, links and identifiers. Reopen and render the actual artifact; distinguish verified properties from unsupported or unchecked ones.
