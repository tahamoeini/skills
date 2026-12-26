# Independent-review pass

This is a documented self-review of the candidate. It is not external independent validation. No outside maintainer, native Persian reviewer or target-application reviewer participated in this session.

| Perspective | Review focus | Finding and action |
|---|---|---|
| Open-source maintainer | Stable IDs, license, generated files, package autonomy | Existing IDs and MIT/branding boundary remain. New packages use local resources and no new dependencies. Catalog artifacts are generated from collection metadata. |
| AI agent architect | Routing, handoffs, stale state, tool assumptions | Shared contracts define status and evidence boundaries without a mandatory runtime. Routing uses optional relationships and minimum sufficient skill sets. |
| Software engineer | Deterministic scope, edge cases, compatibility | The normalizer preserves leading zeros, separates prose character mapping from identifier handling, and tests synthetic phone, Luhn and IBAN checksum behavior. No date or national-ID algorithm is claimed. |
| Security reviewer | Public data, injection, Unicode, acquisition | Synthetic fixtures and private-profile guidance are added. Bidi scanning allows ZWNJ/ZWJ. Gitleaks and dependency controls remain. Scanner coverage is narrow and manual review remains necessary. |
| QA engineer | Acceptance evidence, negatives, regression | New packages include positive and non-trigger cases. Persian suite distinguishes deterministic, human and mixed evaluation. Final test evidence is in the validation report. |
| Persian-speaking user | Natural Persian, varieties, RTL, mixed script | Persian overview and guide explicitly separate language from locale and preserve variety, ZWNJ and identifier boundaries. Only internal language review was performed. |
| International user | Regional assumptions, portability, host support | Iranian conventions are opt-in and current claims require official sources. Host features and external activation remain unmeasured. |
| Iranian developer | Payment/data claims and reliability | Payment and research capabilities are consolidated into existing packages. No private message fields, institution rules, settlement schedule or ownership claim is embedded. |
| Academic researcher | Source identity, methods, novelty and attribution | Research profiles require source/date/provenance; academic writing keeps method and limitation claims visible. Designed cases are not a validated benchmark. |
| Product manager | User outcome, acceptance and release readiness | Requirement lifecycle, artifact profiles and capability traceability connect objectives to evidence. Release remains a proposal until CI and maintainer review complete. |

## Actionable findings addressed
- Added missing negative/non-trigger and edge evaluation cases for upgraded requirements, model evaluation, multilingual documents and presentations.
- Fixed phone-prefix normalization and IBAN synthetic checksum calculation after focused tests exposed defects.
- Updated collection relationships and bilingual tags, then regenerated the machine-readable artifacts.
- Added an exact location-reporting bidi scanner instead of treating all invisible Persian characters as suspicious.

## Remaining independent checks
External native-language review, actual Google Docs/PPTX rendering in target applications, cross-host/model evaluation, current official Iranian procedure/regulation research for a concrete task, and the complete release CI/history scan remain open.
