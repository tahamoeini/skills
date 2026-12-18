# Product analytics: choose one mode first

Do not blend measurement design, observational analysis and experiments into one claim. State which mode is being performed and what it can establish.

## 1. Measurement and instrumentation design

Start with the product decision and construct. Define a metric tree (outcome, leading indicators, guardrails), unit of analysis, numerator, denominator, eligible population, event semantics, identity rules, timezone, deduplication, late-arriving data and exclusions. Specify event name, actor/object, timestamp, required properties, allowed values, source system, owner, consent/privacy purpose and QA cases. Check whether the instrumentation actually captures the intended behavior before treating the metric as available.

## 2. Observational analysis

Document source tables, joins and cardinality before aggregating. Define cohorts, exposure, time windows and censoring consistently. Useful views include funnel conversion, retention/cohort curves, activation, engagement and segments, but each must retain its eligible denominator and data coverage. Investigate missingness, selection, survivorship, seasonality and confounding. Describe associations; do not attribute an outcome to feature use without a defensible causal design.

## 3. Experimental evaluation

Pre-specify hypothesis, target population, treatment, assignment unit, exposure, primary metric, guardrails, estimand, duration and decision rule. Check randomization and sample-ratio balance; account for contamination, repeated users, clustering, novelty, multiple comparisons and missing outcomes. State power/sample-size assumptions and minimum detectable effect; do not invent them when variance/base rate is absent. Choose a valid fixed-horizon or sequential method before inspecting results. Do not stop or change the primary outcome opportunistically. Report effect size and uncertainty alongside statistical and practical significance; define handling for inconclusive or harmful results.

## Interpretation and release

Separate data-quality findings from product interpretation. Compare benefit with guardrails, operational cost, segment effects and implementation limits. A negative, null or inconclusive result is a valid result. Record the decision, decision owner, monitoring window, rollback trigger and follow-up measurement. Keep raw sensitive records in their authorized environment.
