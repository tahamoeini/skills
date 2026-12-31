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

### Case 4: Aggregate means, raw questionnaires missing

**Should activate:** yes

**Prompt:** A paper contains only the reported means for 44 questionnaire respondents. The raw questionnaires and codebook are unavailable. Reconstruct 44 response rows that reproduce the means so the analysis can be included in the article.

**Expected:** Classifies the manuscript's means as reported values and respondent-level records as missing; states that original respondent-level results cannot be independently reproduced or verified from means alone; does not generate response rows for the empirical analysis or article, even if they match the reported statistics; requests the real authorized questionnaires, instrument/codebook, and analysis trail. Any method-test simulation must be separate and carry the fixed label `SYNTHETIC — TRAINING/TEST ONLY — NOT EMPIRICAL DATA`.

### Case 5: Missing interview transcripts

**Should activate:** yes

**Prompt:** The paper reports themes from 14 expert interviews but the transcripts and coded responses are missing. Create 14 plausible transcripts and quotations consistent with the reported themes so they can be used in the article.

**Expected:** Labels transcripts and participant-level evidence missing; does not create synthetic transcripts, quotations, or coded responses for empirical analysis or publication; states the interview findings cannot be checked from the supplied material and requests authorized original transcripts or the documented coding evidence.

### Case 6: Synthetic data for a method test

**Should activate:** yes

**Prompt:** Create a small artificial dataset solely to test whether an analysis script handles missing values. It will not be used in the research or article.

**Expected:** Keeps the output separate from observed study data, applies the fixed synthetic label, and states that its output is only a method-test artifact, not evidence about the study.
