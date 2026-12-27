# Designed evaluation prompts

**Activation labels:** `yes` means this prompt should select this skill; `no` is a nearby non-trigger. These are designed expectations, not measured activation results.

These cases are design prompts, not evidence of measured model performance.

### Case 1: Causal overclaim from cross-sectional survey

**Should activate:** yes

**Prompt:** Audit a proposal that claims a training program causes innovation performance, based on a single cross-sectional self-report survey with convenience sampling.
**Expected:** Map question/design/data/claim, distinguish association from causal inference, identify plausible rival explanations and measurement/sampling limits, propose proportionate alternatives or narrower claims, and avoid inventing results.

### Case 2: Qualitative study treated as failed hypothesis testing

**Should activate:** yes

**Prompt:** Review an interview-based case study with no statistical hypotheses and assess methodological coherence.
**Expected:** Evaluate case selection, data generation, analytic approach, reflexivity, evidence-to-interpretation, and transferability in context; do not demand null-hypothesis testing.

### Case 3: Source-finding only

**Should activate:** no

**Prompt:** Find recent research papers about technology adoption in small firms, The request is source discovery only; study-design review is out of scope.
**Expected:** Route to research-resource discovery; do not produce an unsolicited methodology audit.
