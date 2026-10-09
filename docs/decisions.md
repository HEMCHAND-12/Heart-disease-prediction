# Reproduction Decisions

Updated: 2026-10-06

## Isolated paper-protocol replication (2026-10-09)

This is a separate, deliberately leaky replication path in
`scripts/paper_protocol_replication.py`; its ledger is
`results/paper_protocol_replication.csv`. These rows are not inputs to the
final model, threshold selection, model artifacts, or demo. The ordinary
leakage checks and train-only main-result path remain in force.

The three diabetes protocol variants (seeds 42, 0, 1, 2) are defined as:

- `paper_random_split` (A): plain stratified random 80/20 row split, no
  duplicate removal or grouping; preprocessing/reduction fits on training rows.
- `paper_reduce_first` (B): for an actual reducer, full-data preprocessing and
  that reducer fit before a predictor-grouped approximately 80/20 split. The
  no-reduction cell has no reducer to leak and keeps preprocessing train-fitted.
  This controls identical predictor overlap while exposing the reduce-first
  ordering. `reducer_scope` is the assigned protocol label in the CSV; for the
  no-reduction cell, that field can say `full_data_leaky` for B/C even though
  there is no reducer and preprocessing remains train-fitted.
- `paper_random_reduce_first` (C): for an actual reducer, full-data
  preprocessing and reduction fit before the plain stratified random 80/20 row
  split. The no-reduction cell keeps preprocessing train-fitted. This combines
  reduction leakage with duplicate overlap across partitions.

All three run no reduction, RFE, LDA, or Factor Analysis, and ROS, SMOTE, or
ADASYN on training rows only. RFE selects half of the encoded inputs because
the base paper does not publish a reproducible feature count. LDA uses one
component; FA uses at most four. Models are the Table 2-parameter PaRSEL stack
and PAC, Ridge, SGD, XGBoost, and the project's documented LogitBoost-style
surrogate. PaRSEL keeps its training-only OOF meta layer and resamples only
the OOF training fold; the intentionally leaked object is the upstream
preprocessor/reducer in B and C. Standalone weighted F1 is recorded alongside
binary F1 to make averaging differences visible. Every configuration fit,
including reducer fits, runs in a killable child with a 600-second wall limit;
the parent process alone appends to the new CSV.

The observed predictor-overlap counts from the deterministic split plan are
1,185 / 1,225 / 1,177 / 1,196 diabetes test rows for random seeds 42 / 0 / 1 /
2, respectively; grouped B has zero by construction. Heart random A/C has 5
overlapping predictor rows and grouped B has zero. The heart cleaning rule
leaves 68,622 rows. As in the established heart analysis, all three samplers
are no-ops when the training class-count gap is at most 1%; therefore the heart
comparison cannot show a balancing benefit.

For the heart track, use seed 42 and the same A/B/C definitions and grid. The
extra `paper_style_cleaning` row family removes duplicate predictor/label
records (ignoring the source ID), then filters rows outside height 100–250 cm,
weight 20–300 kg, systolic pressure 60–250 mmHg, diastolic pressure 30–150
mmHg, or with diastolic pressure not below systolic. This cleaning is applied
before the split and is only a paper-size sensitivity experiment; it does not
replace or alter the tracked source or leakage-free heart results.

`logitboost` and `smote-variants` are not installed in the main environment.
No package installation is authorized in this run. The optional true
LogitBoost and specialized sampler attempts are therefore skipped; no
surrogate or alternate sampler is presented under those names.

## Final Model Selection (2026-10-06)

Selection uses cross-validation and training-derived evidence only. The untouched
test split is excluded from model and threshold selection. The E1/E4/E5 F1 means
below are the saved seed-level CV means and their 95% t intervals:

| Candidate | CV mean F1 (95% CI) | Decision evidence |
|---|---:|---|
| E1 PaRSEL, ROS, gradient-boosting meta-learner | 0.7836 [0.7707, 0.7965] | Baseline candidate |
| E4 ROS, LogitBoost-style meta-learner | 0.8067 [0.8025, 0.8110] | Higher than baseline |
| E4 ROS, logistic-regression meta-learner | 0.7908 [0.7889, 0.7926] | Simpler meta-learner, lower F1 |
| E5 class-weighted, LogitBoost-style | 0.8080 [0.8036, 0.8124] | Second-highest candidate |
| E5 ROS, LogitBoost-style | 0.8067 [0.8025, 0.8110] | Matches E4 ROS configuration |
| E5 SMOTE, LogitBoost-style | 0.8122 [0.8097, 0.8147] | Highest candidate mean F1 |
| E5 SMOTE, logistic-regression meta-learner | 0.8017 [0.7974, 0.8060] | Below the selected candidate |
| E6 isotonic calibration | No CV F1 interval recorded | Its saved Brier comparison is test-set based and baseline-specific, so it is not selection evidence for a different candidate |

RFE selected all eight predictors and is treated as no reduction. I select the
E5 SMOTE + LogitBoost-style surrogate with all eight predictors. It has the
highest saved CV mean F1 and its lower confidence bound is above the next
candidate's mean. The meta-estimator uses E5's 100-tree gradient boosting
configuration, not the distinct 400-tree Phase 1 paper-parameter surrogate.
No isotonic calibrator is selected because there is no candidate-matched,
training-only CV calibration comparison in the saved evidence. This is also the
simpler choice given that limitation.

The two operating thresholds will be derived from one group-safe holdout within
the training split only: the default threshold maximizes validation F1; the
screening threshold is the highest validation threshold that achieves recall
of at least 0.90. The default app option is max-F1 because it is the balanced
F1 operating point; screening is an explicitly separate high-recall trade-off.
Both thresholds and the validation procedure will be frozen in the final model
artifact/card. The test set will be evaluated only after this choice and final
training are complete.

Final training outcome: the selected SMOTE + LogitBoost-style model was trained
on all 79,999 paper-faithful training rows (73,199 negative, 6,800 positive).
The separate group-safe train validation fold contained 16,000 rows (14,640
negative, 1,360 positive). It froze the default max-F1 threshold at 0.586495
and the screening threshold at 0.108906. The final artifact has no calibrator;
its model card identifies the positive-class score as uncalibrated. Both
thresholds were fixed before evaluation on the untouched test split.

One test evaluation used the frozen probabilities at both thresholds. At the
default max-F1 point, the final model scored 0.9695 accuracy, 0.9690 precision,
0.6618 recall, 0.7864 F1, 0.9980 specificity, 0.8299 balanced accuracy,
0.9710 ROC-AUC, 0.8564 PR-AUC, and 0.0255 Brier score; its confusion counts
were [TN 18,265, FP 36, FN 575, TP 1,125]. The screening point scored 0.9152
accuracy, 0.5005 precision, 0.8706 recall, 0.6356 F1, 0.9193 specificity,
0.8949 balanced accuracy, with [TN 16,824, FP 1,477, FN 220, TP 1,480]. The
same score vector gives ROC-AUC 0.9710, PR-AUC 0.8564, and Brier 0.0255 at
either threshold.

Compared with the Phase 1 ROS baseline's default threshold on the same test
set (accuracy 0.9544, precision 0.7472, recall 0.7006, F1 0.7231, specificity
0.9780, balanced accuracy 0.8393, ROC-AUC 0.9607, PR-AUC 0.6470), the final
default point is better on accuracy, precision, F1, specificity, ROC-AUC, PR-AUC,
and Brier, and lower on recall and balanced accuracy. The paired tests
detect a difference (McNemar p=7.69e-41; DeLong p=1.39e-19); this supports a
F1/ranking improvement with the stated trade-offs, not universal superiority.

## Data and Split

- The primary target is the `diabetes` column in the 100,000-row diabetes source. `cardio_train.csv` is not merged or used in this experiment.
- Remove exact duplicate full rows once, before splitting. This is required because the current source has 3,854 exact duplicates and its existing row split puts 1,091 exact rows in both train and test. Keep the first copy in source order and log the number removed.
- Create one stratified 80/20 split with `random_state=42`; persist the raw train/test rows and reuse them across all experiments. The paper says split before balancing but does not publish a split ratio or seed, so this is a documented reproduction choice, not a claim that the split matches the authors'.
- Run a secondary `StratifiedGroupKFold`-based holdout grouped on the identical predictor tuple. This is the strict generalization check; preserve any conflicting-label groups as groups rather than splitting them apart.
- Do not overwrite the existing tracked ROS files. They remain audit artifacts because of their train/test overlap.

## Preprocessing and Model Inputs

- The raw source has no missing cells. Assert this; if missing cells appear in a later input, reject that input rather than silently dropping different rows from train and test.
- Fit category encoders on training rows only, with an explicit unknown-category value for test-time categories.
- The paper says outliers were removed but gives no feature bounds or rule. Use train-fitted 1.5-IQR winsorization for continuous columns (`age`, `bmi`, `HbA1c_level`, `blood_glucose_level`): learn bounds from train only, cap train and test with those same bounds, and report this as a deviation from unspecified paper preprocessing. Do not drop test rows.
- Standardize numeric inputs for PAC, Ridge, SGD, LDA, and Factor Analysis where scale matters. Keep XGBoost unscaled. Fit each scaler on the relevant training fold only.
- Fit RFE, LDA, and Factor Analysis on training data only; apply the fitted transform unchanged to validation/test rows. For RFE, use Random Forest and select feature count using training-only CV.
- Apply samplers only after the reducer and only to training data. In stacking OOF generation, resampling must happen separately inside each OOF training fold so copied/synthetic points do not enter the OOF validation fold.

## Classifiers and Search

- Use the user-specified Table 2 starting parameters for the paper-configured variant. Record any unsupported parameter combinations explicitly instead of silently substituting them.
- Use stratified 5-fold out-of-fold decision scores from PAC, Ridge, and SGD, and probabilities/scores from XGBoost, to train the stack's meta layer.
- The paper names LogitBoost but does not give a sufficiently reproducible implementation. Use scikit-learn `GradientBoostingClassifier(loss="log_loss")` with the supplied learning rate/tree settings as a documented LogitBoost-style surrogate if no maintained canonical implementation is available. Do not label this as exact LogitBoost.
- Run `RandomizedSearchCV` only within the fixed training set, with stratified folds and average precision as the search objective because the untouched evaluation set is strongly imbalanced. Store the search space, seed, CV settings, and chosen parameters. The reported-paper-parameter run remains separate from the tuned run.

## Reporting and Runtime

- Append experiment rows to `results/all_runs.csv`; assign each a unique run ID and UTC timestamp. Never overwrite earlier experiment results.
- Evaluate every run on the same untouched test split and report accuracy, precision, recall, F1, specificity, ROC-AUC, PR-AUC, confusion counts, fit time, and prediction time.
- Treat library/runtime limitations as deviations. Any deterministic subsampling must be training-only, seeded, and recorded with its original and sampled sizes.
- Compare measured results to paper claims without tuning against the test set. Explain the paper's internal metric inconsistencies and any failure to reproduce rather than adjusting the test protocol to match.
- Generate SHAP plots only after core experiments and comparisons are complete.

## Phase Framing Update (2026-09-30)

- Present the project as an extension of Noor et al., not a reproduction-only project: Phase 1 is the paper-method baseline; Phase 2 is the separately evaluated PaRSEL+ proposal.
- Keep a paper-faithful no-dedup dataset variant, but assign all identical predictor tuples to one partition. A plain row-stratified split would put duplicate records in both train and test, conflicting with the no-leakage requirement. This grouped-stratified split is the primary compromise: it retains all 100,000 rows and approximate 80/20 class-stratified proportions but is not the paper's undocumented split.
- Preserve the earlier 76,916/19,230 deduplicated stratified split and predictor-grouped split as separate robustness variants. Do not overwrite existing result rows; add the new schema fields by a one-time lossless CSV schema migration before appending further runs.
- The single permitted install attempt placed `smote-variants==1.0.1` in `.venv/sampler-install` with `--no-deps` and a 10-minute timeout. Wheel installation completed, but import failed because `metric-learn` is absent. No dependency install was attempted in the main environment and no retry will be made. Mark ProWRAS, LoRAS, MWMOTE, and RWO_sampling unavailable; the wheel remains isolated.
- The standalone ROS/no-reduction rows in `results/all_runs.csv` predate the Phase 1 exact-parameter runner. Preserve them as historical standalone reference rows, but do not treat them as PaRSEL or as a completed Phase 1 comparison.
- The Phase 1 runner uses a 600-second alarm per model/configuration; timeout and sampler/import failures are checkpointed and skipped on resume.
- The requested RandomizedSearchCV ranges are retained, but the search is time-boxed to three seeded parameter draws with 3-fold CV (rather than a broad search) to fit the 600-second per-run budget. Report this as a limited tuned variant, not exhaustive hyperparameter optimization.
- First successful Phase 1 primary run (paper-faithful, ROS, no reducer, untuned PaRSEL): accuracy 0.9544, precision 0.7472, recall 0.7006, F1 0.7231, specificity 0.97798, balanced accuracy 0.8393, ROC-AUC 0.9607, PR-AUC 0.6470. This does not reproduce the paper's approximate 97% accuracy / 80% F1 or 98% ROC-AUC claims; do not tune against the test set to close the gap.
- Direct ROS verification on paper-faithful training labels: pre-ROS counts {0: 73,199, 1: 6,800}; post-ROS counts {0: 73,199, 1: 73,199}; 146,398 rows. This is nine examples per class below the paper's 73,208 due to the group-safe split allocation.
- Train-only randomized-search Phase 1 variant completed after three candidate draws (3-fold CV; same untouched test): learning_rate=0.1, max_depth=7, n_estimators=152; accuracy 0.9636, precision 0.8495, recall 0.6941, F1 0.7640, ROC-AUC 0.9713, PR-AUC 0.8458. Its ROS/no-reducer configuration differs from the paper's ProWRAS+LDA Table 4 tuned narrative, so this comparison is not configuration-matched. Keep the untuned model as the primary baseline.

## LDA Diagnostic Hypothesis (before run)

Hypothesis: binary LDA is producing the expected one-dimensional, finite projection; the observed ROS+LDA loss is due to information compression and/or the fitted class prior, not a malformed input shape.
Discriminator: inspect train/test shape and NaNs, then compare the five standalone learners using LDA fitted on imbalanced training data versus LDA fitted on ROS-balanced training data, with the same untouched test rows.

LDA diagnostic outcome: scaled, train-fitted preprocessing produced 79,999 x 8 training and 20,001 x 8 test inputs; both contained no NaNs. Binary LDA produced exactly 79,999 x 1 and 20,001 x 1 finite arrays. Standalone mean F1 across PAC/Ridge/SGD/XGBoost/LogitBoost surrogate was 0.530 with LDA fitted on imbalanced train and 0.564 when LDA was fitted on ROS-balanced train; mean ROC-AUC was 0.949 and 0.955 respectively. Individual LDA standalone F1 ranged 0.413-0.579 (imbalanced prior) and 0.545-0.577 (balanced prior), versus no-reduction standalone F1 0.505-0.678. Shape/scaling/NaN handling is correct. The LDA collapse is consistent with genuine one-component information compression, with class prior contributing; the larger PaRSEL drop to F1 0.492 may additionally reflect stack score/meta-threshold behavior and needs E2 calibration/threshold analysis.

## RFE Runtime Decision (before rerun)

Hypothesis: one training-only CV selection of RFE feature count, followed by fold-local Random Forest RFE using that fixed count, will finish within the run budget without changing test evaluation.
Discriminator: rerun ROS+RFE once with the selected count and selected feature names saved in reducer_metadata; compare only on the fixed untouched test and label this count-selection compromise.

- Compromise: select `n_features` once by 3-fold average-precision CV on the training split, then reuse that fixed count inside OOF folds and the final train fit. Random Forest RFE remains fit only on each relevant training partition, with at most 100 trees. This is faster than independently selecting feature count inside every OOF fold, but the count selection sees the full training labels; the untouched test remains isolated.
- RFE implementation correction: the first fixed-count rerun passed a zero-row validation frame into the imputer and failed. The corrected path fits the train-only preprocessor and transforms one actual training row to establish the input shape, then selects count by train-only CV. Failed `rfe_fixedn_v2` rows are preserved; corrected attempts use `rfe_fixedn_v3` keys.
- Factor Analysis runtime deviation: the primary ROS+FA PaRSEL configuration continued beyond 10 minutes without checkpointing, so it was terminated and recorded as failed/interrupted (`phase1:paper_faithful:ROS:FA:PaRSEL:42`). The alarm did not preempt the long-running native operation. No result is inferred for that configuration.

## PaRSEL+ E1 Hypothesis (before run)

Hypothesis: repeated five-fold CV over five fixed seeds will show that the primary PaRSEL baseline's apparent high accuracy coexists with materially weaker minority-class precision/PR-AUC than ranking metrics alone suggest.
Discriminator: report mean, standard deviation, and 95% intervals across the five-seed CV for fixed standalone alternatives, and compare paired test-set predictions/scores to the saved PaRSEL baseline with McNemar and DeLong tests.

## PaRSEL+ E2 Hypothesis (before run)

Hypothesis: selecting a threshold on a training-only validation fold can raise PaRSEL recall to at least 0.90, while lowering precision relative to its default-threshold held-out result.
Discriminator: choose max-F1 and recall-constrained thresholds on the same validation predictions, then evaluate each exactly once on the untouched test set and record the precision/recall trade-off.

## Handoff While E1 Runs (2026-09-30)

- Added read-only `scripts/status.py` and `make status`; it reads process state and CSVs but never writes experiment results. Its E1 row estimate is one runtime-plan row plus 15 PaRSEL folds, 125 standalone folds, 48 metric summaries, and 5 paired held-out rows: 194 rows.
- Added ignore patterns for future logs, per-run figures, prepared split CSVs, caches, and virtual environments. Existing tracked generated artifacts were not removed or rewritten.
- Drafted the report problem statement, paper limitations, leakage-free methodology, and threats-to-validity sections without inventing PaRSEL+ numbers.
- Added unlaunched E4-E8 helper code and synthetic unit tests. These helpers do not write `extension_results.csv` until a future explicit runner invokes them with extension run keys.
- Added an untrained Streamlit shell in `app.py`. It refuses prediction until a separately validated pipeline and frozen threshold are saved; it displays an educational-use-only/non-diagnosis notice.
- E1 remains the only active experiment writer. E2 and Phase 1 queue resumption remain intentionally blocked until E1 finishes and is checked with `make status`.

## E4 Outcome (2026-10-05)

- E4 completed with three shared base-OOF caches, nine CV meta rows (three seeds x three meta-learners), and three fixed-test paired rows. No base model was refit separately for each meta learner.
- LogitBoost-style CV mean F1 was 0.8067 and held-out p-values versus baseline were McNemar 9.60e-40 / DeLong 6.49e-37. It improved precision/F1/ranking but reduced recall, so the verdict is mixed, not universal improvement.
- Logistic regression CV mean F1 was 0.7908 and held-out p-values were McNemar 1.13e-19 / DeLong 7.45e-35. It improved all listed held-out metrics versus the baseline in this fixed split; this is an E4 result, not a clinical superiority claim.
- Weighted average CV mean F1 was 0.7314 and held-out p-values were McNemar 0.330 / DeLong 0.457. Verdict: no significant difference; no improvement claim.
- The paired baseline is the unchanged `phase1:paper_faithful:ROS:none:PaRSEL:42` run, seed 42, ROS, no reduction, 79,999/20,001 split, with its saved 20,001 predictions.

## E5 Outcome (2026-10-05)

- E5 completed 33 rows: 9 shared strategy/seed OOF base caches, 18 CV rows (3 strategies x 2 meta-learners x 3 seeds), and 6 paired held-out rows. All statuses are `ok`; keys are unique.
- Class-weight LogitBoost-style achieved CV F1 0.8080 +/- 0.0018; its held-out F1 was 0.7814 with recall 0.6665. Class-weight logistic regression achieved CV F1 0.7908 +/- 0.0007; held-out F1 was 0.7801 with recall 0.7294.
- ROS and SMOTE comparisons are in `docs/final_report.md`. Results are mixed by metric and operating point; do not claim a universal best balancing strategy. Paired held-out p-values are significant for these configurations, but those tests do not remove single-split uncertainty.

## E2 Outcome (2026-10-05)

- E2 selected thresholds on a group-safe validation partition from training only and evaluated once on the untouched test. Default 0.5: precision 0.7472, recall 0.7006, F1 0.7231, specificity 0.9780, balanced accuracy 0.8393, [TN, FP, FN, TP] = [17,898, 403, 509, 1,191]. Max-F1 threshold 0.613937: precision 0.7646, recall 0.6876, F1 0.7241, specificity 0.9803, balanced accuracy 0.8340, [17,941, 360, 531, 1,169]. Recall-target threshold 0.081557: precision 0.4649, recall 0.8888, F1 0.6105, specificity 0.9050, balanced accuracy 0.8969, [16,562, 1,739, 189, 1,511].
- Max-F1 gave no meaningful gain. The recall-target variant is a precision/recall trade-off, with about 4.2 additional false alarms per additional true positive; its validation recall target was not fully preserved on test. ROS-inflated, uncalibrated scores explain why the max-F1 threshold is 0.61 rather than a calibrated probability.

## Heart/Cardio Extension Protocol (2026-10-06)

- Use only tracked `data/cardio_train.csv`, read with `sep=";"`; source SHA-256 is `21a705d23381b0dfd6a6416da701b490744f1fc3b47e9ff3db3968c420ffa10c`, last changed in commit `3e1631ce968eac591aa14b9018066d837c0fc062`. The loose root copy is byte-identical but remains untracked and unused.
- Keep the heart task separate from the diabetes reproduction variant. The source has 70,000 rows, 11 predictors after dropping `id`, and class counts 35,021/34,979. Preserve all rows; do not sample down to Table 12's approximate 50,000. This differs from the paper's reported size.
- Create `heart_cardio` using a stratified 80/20 split, seed 42. Save converted splits under `splits/`; source file is read-only. Convert age days to years only in derived splits. Keep invalid-looking BP/height/weight observations, flag them in the audit, and use training-fitted 1.5-IQR caps for numeric inputs.
- Since class count gaps stay below 1%, skip ROS, SMOTE, and ADASYN as no-ops; claim no balancing benefit. ProWRAS is unavailable because the optional `smote-variants` import is unavailable. Reducers are fit on training data before any sampling. RFE uses 50% of encoded inputs (8 of 16 in this encoder); record selected count.
- The first exploratory run applied samplers despite the small class gap and wrote 12 rows before the no-op rule was applied. Those rows stay preserved in the append-only heart ledger and are superseded by `balanced_noop_v2` rows; exclude exploratory rows from final comparisons.
- Final heart-model choice uses training-only cross-validation. Freeze max-F1 and recall-at-least-0.90 thresholds using a validation partition within training, train the selected pipeline once on all heart training rows, and evaluate it once on the untouched 14,000-row test split. Save the source identity in the model card. Do not tune toward Table 12 test values.
- The highest mean-F1 CV candidate was XGBoost + RFE (0.7243), but its full-training RFE fit exceeded the 600-second limit and the child was killed before saving an artifact. No final-test attempt marker or prediction was written. This failed fit is retained in the append-only ledger; continue in descending CV-F1 order and select the first candidate whose train/validation and full-training fits finish within the same limit.
- Compare Table 12's reported ProWRAS+LDA values (98% accuracy, 95% F1, 94% precision, 97% recall) descriptively. Use the verdict reproduced / partially reproduced / not reproduced / not comparable based on configuration and data comparability. The cardiovascular experiment is an extension; diabetes results remain the reproduction of the paper's main tables.
- CV completed for all 18 model/reducer pairs. The top mean F1 values were XGBoost+RFE 0.7243, XGBoost+LDA 0.7230, XGBoost+none 0.7222, PaRSEL+RFE 0.7200, and LogitBoost surrogate+RFE 0.7192; all candidate means and fold SDs are in the report and result CSV.
- Runtime fallback outcomes: XGBoost+RFE exceeded 600 seconds on its full fit; XGBoost+LDA exceeded the limit on its full fit; XGBoost+none and PaRSEL+RFE exceeded the limit during validation fitting. These failed children were killed and recorded; no test result selected the fallback. The saved final model is the standalone LogitBoost-style surrogate+RFE, the highest CV-F1 candidate whose validation and full-training fits completed within the limit.
- Frozen thresholds from the train-side validation partition are max-F1 0.369733 (default) and recall-at-least-0.90 0.258559. The one final test evaluation is recorded in `results/heart_experiments.csv`; test recall at the screening threshold was 0.899800, so the validation target was not preserved. The artifact/card are `models/heart_pipeline.joblib` and `models/heart_model_card.json`.
