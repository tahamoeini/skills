# AI workflow threat and privacy assessment

Use this as a scoped design/configuration review. It is not penetration testing, an audit opinion or security certification.

## Review method

1. Agree on system boundary, intended use, out-of-scope areas, data classes, environments and whether any testing is explicitly authorized.
2. Inventory assets, identities, models/providers, prompts, tools, retrieved sources, memory, logs, dependencies, human approvals and external effects.
3. Map trust boundaries and data/action flows. Consider direct and indirect prompt injection, tool misuse, excessive permissions/autonomy, sensitive-data exposure, insecure output handling, retrieval/memory poisoning, supply-chain compromise, cross-agent trust, denial of service and audit gaps.
4. Write each threat as a scenario with preconditions and an attack/failure path. Identify impact to confidentiality, integrity, availability, privacy and users; record evidence, existing controls, control gaps, likelihood rationale, severity and uncertainty.
5. Recommend prioritized controls and a verification procedure. State owner, status, residual risk and what evidence would close the finding.
6. Reassess after control changes; do not mark a risk closed from a policy statement alone.

## Finding record

`ID | asset | boundary | scenario | preconditions | path | impact | evidence | existing controls | gap | severity/rationale | remediation | owner | verification | residual risk | status`

Separate static design review, configuration review, authorized technical testing and independent certification in the report. Never conduct active testing or expose a real secret without explicit scope and authorization. Prefer redacted/synthetic examples and least privilege.

## Frameworks and versioning

Use the [OWASP GenAI LLM Top 10 2026](https://genai.owasp.org/top-10-for-llm-applications-2026/) and the [NIST AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework) as optional lenses, not exhaustive checklists or proof of compliance. NIST states that AI RMF 1.0 is being revised; record the publication/version consulted and recheck the official source at review time. Select conventional threat-modeling methods such as STRIDE only when they help identify concrete system threats.
