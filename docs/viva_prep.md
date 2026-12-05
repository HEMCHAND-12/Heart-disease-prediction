# Viva preparation — evidence-bound answers

Use the generated tables and exact run keys during the viva. Code tests are not predictive-performance evidence. Refresh with `python -m scripts.paper_comparison --refresh` before presenting.

1. **What did you reproduce?** The paper's main-table schema matches the diabetes source used here; its cardiovascular Table 12 is a separate track. Datasets and targets are not merged. This is critical reproduction plus explicitly labelled extensions.
2. **Is every paper method now successfully evaluated?** No. The comparison files show `ok`, `failed`, `blocked` and `missing`. `not run` is not zero accuracy. Implemented code and a passing synthetic test do not establish a project result.
3. **Why do paper and project numbers differ?** Split, cleaning, averaging and implementation details differ or are underspecified. The source table values are preserved, including inconsistencies; no test tuning was used to chase them. A discrepancy alone does not establish that the paper is wrong.
4. **Why do you keep historical results?** They are immutable evidence. Historical heart stacks used ordinary stratified OOF partitions. New grouped implementations do not retroactively certify or replace old runs.
5. **How are new splits protected?** Identical raw predictor tuples stay in one grouped partition, including conflicting-label groups. Learned preprocessing, reduction and sampling are fitted on training rows within each CV/OOF fold. Grouping by predictors does not prove subject-level independence when patient identifiers are absent.
6. **What exactly does J8 optimise?** Mean average precision on grouped training CV within the candidate bank committed in `configs/training_search_v1.json`. Ties use file order. The threshold and budget are frozen before fitting. It is not best test accuracy or exhaustive optimisation.
7. **Can the search read old test results?** Candidate ranking reads only the CV checkpoint ledger. The final-test ledger is consulted only to block repeat scoring, not to rank models. Final-test markers are written after training-only selection.
8. **How does tuning resume?** Each fold has a pre-fit marker and a terminal CSV row. Completed/failed folds are reused; an interrupted fold requires a new explicit version. Config/source/code/environment drift is rejected. A final result cannot be rescored by changing a recovery key.
9. **What if all candidates fail?** J8 remains blocked with no eligible winner. Failures are not replaced by a different sampler or a test-selected fallback.
10. **Is the new LogitBoost the old surrogate renamed?** No. `LogitBoost_true` uses working responses and curvature weights with regression-tree Newton updates. `LogitBoost_surrogate` remains the historical gradient-boosting estimator. Both labels and configuration differences remain explicit.
11. **Are ProWRAS and LoRAS original reference code?** No: they are labelled “re-implementation, not reference code”. Defaults and departures are documented. MWMOTE/RWOS retain audited package implementations. Author-code numerical equivalence has not been established for the reimplementations.
12. **Why might balancing do nothing on heart data?** The configured near-balanced policy skips sampling when the class-count gap is within tolerance. Before/after counts are recorded. A skipped sampler is not evidence that balancing improved performance.
13. **What does an A/C protocol gap establish?** Only the difference for a prespecified matched track/model/sampler/reducer/seed. Literal A is labelled “paper protocol - not a valid generalisation estimate”. Missing or ambiguous pairs yield no numeric gap. It is not a universal causal explanation of every paper result.
14. **Did you reach a chosen accuracy target?** We do not optimise toward one. Use the current ledger rows to answer what was observed. Neither an observed maximum nor a paper target is a theoretical ceiling or a clinical claim.
15. **Why not feed Pima into the final model?** Pima lacks required predictors. Manufacturing them would invalidate the experiment. The new `diabetes_shared_features_v1` is a different logistic-regression model using only age, BMI and glucose.
16. **Is the shared-feature external experiment directly comparable?** No. Pima's glucose measurement differs from the development variable's unverified test definition, and population/diagnosis criteria may differ. It is a bounded transfer experiment, not validation of the final eight-feature model or clinical readiness.
17. **Where are external preprocessing statistics learned?** Only from development training rows. Zero BMI/glucose handling is fixed; median imputation and scaling are development-fitted. Pima is neither used for threshold choice nor incorporated into training.
18. **What about matching feature triples across cohorts?** Their count is reported. They are not used to cherry-pick external cases or filter training based on the external set. Coincident triples are not patient identifiers; independence remains a limitation.
19. **What do the separate operating thresholds mean?** Historical model thresholds were frozen on training-side validation. The new tuning/shared-feature experiments instead use their explicitly fixed threshold. Scores are not automatically calibrated probabilities.
20. **Why report more than accuracy?** Class imbalance and threshold trade-offs require precision, recall, F1 and ranking metrics. The paper's F1 averaging conventions are not fully specified; this project reports binary F1 explicitly.
21. **What can be claimed about LightGBM/CatBoost?** Definitions and synthetic tests exist. Their project evaluation is only established by corresponding ledger rows; the generated slides preserve planned/not-run status otherwise.
22. **What remains unverified?** Full-size new tuning and external runs, Pima source authentication and measurement equivalence, original-author sampler equivalence, and clinical generalisation. The optional Word renderer also needs python-docx in the current environment.

## Frozen historical model rows

These values are read directly from saved ledgers. They describe the original saved models, not new J8/J9 results or a test-selected winner.

| Model scope | Run key | Accuracy | F1 | Recall |
|---|---|---:|---:|---:|
| Original diabetes final model | `FINAL:test:max_f1:SMOTE:LogitBoost_style` | 0.9694515274236288 | 0.7864383082838169 | 0.6617647058823529 |
| Original heart final model | `HEART:FINAL_TEST:max_f1:LogitBoost_surrogate:RFE:seed42` | 0.7052857142857143 | 0.7320779220779221 | 0.8057461406518011 |
