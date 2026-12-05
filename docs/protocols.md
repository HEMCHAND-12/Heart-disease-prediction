# Legacy and corrected evaluation protocols

Existing row labels and run keys are immutable. The legacy 1,152-cell grid and corrected 1,152-cell grid are different experiments, not two parts of one completed grid. Read `dataset_variant`, `split_protocol`, `reducer_scope`, overlap count, model and status together; a label alone does not certify validity.

| Grid / variant | Outer partition | Fitted preprocessing and reduction | Stack OOF path | Strict master-task validity |
|---|---|---|---|---|
| Legacy A: `paper_random_split` | Random stratified rows; identical predictors can overlap | Training only for outer split | Ordinary stratified OOF, upstream transforms reused | Not valid under the duplicate/group and fold-local rules |
| Legacy B: `paper_reduce_first` | Grouped by raw predictors | Full data for an actual reducer | Ordinary stratified OOF, upstream transforms reused | Actual reducers leak test information; no-reduction standalone is a narrower exception |
| Legacy C: `paper_random_reduce_first` | Random stratified rows | Full data for an actual reducer | Ordinary stratified OOF, upstream transforms reused | Not valid |
| Legacy `paper_style_cleaning` | Random split of filtered heart data | Full data for an actual reducer | Ordinary stratified OOF | Sensitivity diagnostic; not a strict valid estimate |
| Corrected A: `A_literal_reduce_first` | Random stratified rows | Full data for an actual reducer | Grouped OOF, upstream transforms reused | Not valid |
| Corrected B: `B_random_train_only` | Random stratified rows | Training only for outer split | Grouped OOF, upstream transforms reused | Not valid under the duplicate/group and fold-local rules |
| Corrected C: `C_fully_group_safe` | Grouped raw predictor tuples | Outer training only; refitted on each OOF training fold | Grouped OOF; sampler fits only the fold's training rows | Eligible as a leakage-free estimate when terminal status is OK and overlap is zero |
| Corrected `cleaned_C_fully_group_safe` | Grouped filtered heart predictors | Same as corrected C | Same as corrected C | Eligible for the explicitly filtered population, not the raw population |

Corrected rows use `dataset_variant` beginning `audited_v2_`; their initial run-key version is `v2`. Corrected C uses `split_protocol=fully_group_safe` and `reducer_scope=train_only`. Legacy rows keep `paper_protocol_leaky_` dataset variants and their old A/B/C meanings. Grouped OOF in corrected A/B fixes predictor duplication within OOF but does not undo outer duplicate overlap or upstream fitted-transform reuse. All samplers are applied to training rows, including inside OOF training folds.

For reducer `none`, there is no fitted reduction to leak: even full-data protocol labels leave preprocessing training-fitted. Legacy B with no reduction and a standalone model therefore has a group-safe, training-only outer evaluation; it is not made invalid simply by its old label. Its stack path still does not meet the stricter OOF requirements. Conversely A with no reduction does not become fully valid because the random outer split still permits predictor overlap. Check recorded overlap rather than assuming its value.

Cleaning rules in the corrected filtered variant are fixed, documented bounds and duplicate handling; they are not learned from held-out statistics. Filtering changes the population and must be reported separately. No claim of clinical validity follows from passing leakage checks.

Rows with failed/unavailable/started/interrupted status are not measured successful configurations. Durable pre-fit markers without a terminal row are blocked attempts, never zero-valued metrics. Historical rows written before durable marker support lack the new once-only provenance guarantee. Do not retest successful configurations to manufacture that guarantee.

The completed clean_v2 ledger uses group-safe outer and threshold-validation splits. Its heart PaRSEL class still uses ordinary stratified OOF internally, so those stack rows are not certified compliant with every master-task fold rule. The standalone XGBoost/none path has no such internal OOF stage. RFE selection paths need their own nested-CV audit. Historical final-model rows and saved demo artifacts are not retroactively certified by the corrected runner.

New `COMPONENT:` rows use corrected C and a separate component ledger; they do not fill missing legacy/corrected grid cells. New component names, source/code hashes and versions keep the true LogitBoost, project sampler reimplementations and E3 definitions separate from historical results. Algorithmic validity still does not establish paper configuration equivalence: the historical LogitBoost-style surrogate and missing paper settings remain documented differences.

Keep the label **paper protocol - not a valid generalisation estimate** on the leaky or duplicate-overlapping diagnostic tables. Headline comparisons may use only explicitly eligible rows, with population and implementation qualifications. A-versus-C gaps require matched model/sampler/reducer/seed cells; do not compare unrelated maxima or select a model from test performance.

## Opt-in grouped heart implementation

As of the 2026-12-05 code-only follow-up, `GroupSafeHeartPaRSEL` is available in `scripts/grouped_heart.py`. Its grouped split hook leaves the historical class's stratified policy intact. Preprocessing, supervised reduction and sampling remain inside each training fold; group equality uses the original eleven predictors, including groups with conflicting labels. Synthetic tests check fold isolation, deterministic partitioning, preprocessing fit inputs, inference without refitting and serialization. This implementation has not been evaluated on the project holdout or installed into the saved demo pipeline. Historical clean_v2 rows retain their original limitations.

The [evidence report](evidence_status.md) counts unique cells against explicit grid plans, preserves duplicate evidence, and refuses to select among repeated fixed-cell scores. Missing, failed, overlapping, ambiguously duplicated or nonfinite matched comparison inputs produce pending/unavailable status, not a numeric A-versus-C gap.
