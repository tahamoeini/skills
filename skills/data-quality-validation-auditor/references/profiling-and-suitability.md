# Data profiling by grain and intended use

Start with the decision and the entity represented by one row/event. Report numerators and denominators at that grain; field-level completeness does not establish decision fitness.

| Data profile | Checks to consider |
|---|---|
| CSV/spreadsheet | Encoding, delimiter, header uniqueness, row width, blank/null tokens, formula cells, type drift and hidden sheets where relevant |
| Relational database | Keys, foreign-key coverage, join cardinality, duplicate entities, constraints, transaction/time semantics and schema changes |
| Event stream | Event identity, duplicate/replay rate, ordering, late arrival, clock skew, schema version, partition gaps and consumer lag |
| Warehouse/ELT | Source lineage, refresh/freshness, transformation version, reconciliation, incremental-load gaps and access boundaries |
| Time series | Sampling interval, missing periods, timezone/DST, irregular cadence, stale values, temporal leakage and look-ahead bias |
| Survey data | Sampling frame, nonresponse, weighting, question/skip logic, response coding and population inference limits |
| Machine-learning data | Label provenance, leakage across splits, group/time split, duplicate contamination, drift, class imbalance and training/serving skew |

Assess missingness by field, group and time; investigate whether absence can depend on the value or process. Treat outliers as investigation signals, not automatic errors. Check referential and cross-field consistency, temporal validity, distribution shift and sampling bias. State whether data is a full population, sample or partial extract. Protect sensitive fields and avoid printing row values in general reports.

## Included CSV structure helper

`python scripts/profile_csv_structure.py input.csv` streams the file and reports row count, header issues, row-width mismatches and blank cells without printing cell values. `--delimiter` and repeatable `--null-token` configure known file semantics. It is a structural first pass only: it does not establish correct types, business validity, join quality, lineage, representativeness or suitability for inference. Run only on an authorized local copy; keep the report in the same data-handling boundary as the source.
