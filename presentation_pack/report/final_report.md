# A Leakage-Free Stacking Framework for Diabetes Risk Prediction: Critical Evaluation and Extension of PaRSEL

## Abstract

This work is a critical reproduction and extension of Noor et al.'s PaRSEL
study. The main experiment uses a diabetes dataset whose 100,000 rows, eight
predictors, and class counts match the paper's primary data description,
although the paper itself never uses the word “diabetes.” A separate extension
uses the tracked cardiovascular dataset for a Table 12 comparison. We enforce
train-only preprocessing and sampling, use group-safe splits where duplicate
predictors require them, evaluate on held-out imbalanced data, and preserve
failed and unavailable runs. The Phase 1 verdict is **partially reproduced:
SGD at 2 Factor Analysis components only**. The saved diabetes final model is
the selected SMOTE + four-base PaRSEL stack with a gradient-boosting surrogate
meta-learner. Its test-set operating points and the cardiovascular comparison
are reported separately. This is an educational research project, not a
clinical decision system.

**Project status (2026-10-09):** the diabetes reproduction and extensions E1, E2, E4, E5, E6, and E7, both final models, and the two-track demo are complete. The heart-disease Table 12 extension uses only the tracked cardiovascular source. E3 and E8 remain future work. Failed, unavailable, and non-comparable results are identified.

## Executive Summary

<!-- GENERATED-HEART-INTERPRETATION:START -->
### Current observed heart result and sampling interpretation

In 5 recorded heart ProWRAS/LoRAS re-implementation rows, the near-balanced policy **skipped sampling**. Training class counts before and after are identical: [28016, 27983]. These rows follow the configured no-balancing path and provide **no evidence of a ProWRAS or LoRAS sampling benefit**. The names identify requested re-implementations, not reference code; no synthetic observations were added in those final training fits.

The 2 matched ProWRAS/LoRAS model pairs have identical recorded metrics. Prediction vectors were not saved in this component ledger, so equality of every individual prediction cannot be independently checked here.

The largest eligible recorded heart accuracy is **72.9805%**, with ROC-AUC 0.788798, under `COMPONENT:heart:21a705d23381b0dfd6a6416da701b490744f1fc3b47e9ff3db3968c420ffa10c:PaRSEL:ProWRAS_reimplementation:LDA:LogitBoost_true:PAC,Ridge,SGD,XGBoost:seed42:components_v1`. No eligible saved heart result reached 95% or 98% accuracy. This is an observed result, not a theoretical ceiling or a forecast for unfinished experiments.

Historical raw-heart XGBoost recorded ROC-AUC 0.801988 under `HEART:CLEAN:raw_raw:XGBoost:none:max_f1:clean_v2`. Accuracy depends on the decision threshold; AUC measures ranking. These model/reducer comparisons do not isolate threshold effects or establish a causal sampling improvement.
<!-- GENERATED-HEART-INTERPRETATION:END -->

This project evaluates the PaRSEL method described by Noor et al. and extends
the study with leakage controls, model comparisons, frozen thresholds, and a
separate cardiovascular experiment. The paper's main-table features and class
counts match the diabetes prediction dataset; the paper itself does not use
the word “diabetes.” Accordingly, those experiments are labeled the
**reproduction of the paper's main tables (data matches the diabetes dataset)**.

The diabetes Phase 1 baseline reached 95.44% accuracy and 72.31% F1 on the
fixed imbalanced test set. The final SMOTE + PaRSEL stack reached 96.95%
accuracy and 78.64% F1 at its train-validation max-F1 threshold, with 66.18%
recall. The validation-selected screening threshold reached 87.06% test recall
and 91.93% specificity. E1–E7 results are reported with CV intervals, paired
tests, calibration results, SHAP and subgroup summaries where available.

The separate 70,000-row heart dataset produced 70.53% accuracy for the final
surrogate + RFE model at max-F1. The screening threshold reached 89.98% test
recall but only 40.55% specificity. The result is well below Table 12's
reported 98% accuracy; its ProWRAS + LDA setup was unavailable at that historical evaluation and the source
has a different row count. The final heart estimator is a standalone
LogitBoost-style surrogate, not the PaRSEL stack. Candidate timeouts and the
fallback selection are recorded rather than hidden.

All thresholds and preprocessing were selected or fitted on training-side
data. Each final model was evaluated once on its untouched test set. These
results are educational research, not a clinical decision system.

## Contents

- [Introduction and gaps](#introduction-and-gaps-in-the-base-paper)
- [Methodology](#methodology)
- [Baseline reproduction and Phase 1](#baseline-reproduction-vs-paper)
- [PaRSEL+ extensions](#statistical-significance)
- [Final diabetes model](#final-diabetes-model-and-frozen-thresholds)
- [E7 explainability and subgroups](#e7-shap-and-subgroup-metrics)
- [Heart-disease extension](#heart-disease-extension-table-12-evaluation)
- [Paper-protocol replication](#paper-protocol-replication)
- [Limitations and future work](#limitations)
- [References](#references)

## Headline Results Across Both Tracks

The paper column reports the paper's rounded values. Diabetes baseline is the
paper-parameter PaRSEL + ROS + no-reduction row; diabetes final is the saved
SMOTE + PaRSEL model at max-F1. Heart baseline is the closest available
PaRSEL + LDA row with samplers skipped as no-ops; heart final is the saved
surrogate + RFE model at max-F1. The heart baseline and final configurations
do not reproduce Table 12's ProWRAS + LDA setup.

**Table 1. Headline reported and measured performance for the diabetes and heart tracks.**

| Track and metric | Paper report | Our baseline | Final model | Comparability |
|---|---:|---:|---:|---|
| Diabetes — accuracy | about 97% | 95.44% | 96.95% | Not directly comparable: split and pipeline differ |
| Diabetes — precision | above 90% (often about 99%) | 74.72% | 96.90% | Not directly comparable: split and pipeline differ |
| Diabetes — recall | about 67–70% | 70.06% | 66.18% | Not directly comparable: split and pipeline differ |
| Diabetes — F1 | about 80% | 72.31% | 78.64% | Not directly comparable: split and pipeline differ |
| Heart — accuracy | 98% | 71.52% | 70.53% | Historical snapshot: ProWRAS unavailable then; current re-implementation skipped sampling; source size differs |
| Heart — precision | 94% | 72.57% | 67.08% | Historical snapshot: ProWRAS unavailable then; current re-implementation skipped sampling; source size differs |
| Heart — recall | 97% | 69.14% | 80.57% | Historical snapshot: ProWRAS unavailable then; current re-implementation skipped sampling; source size differs |
| Heart — F1 | 95% | 70.81% | 73.21% | Historical snapshot: ProWRAS unavailable then; current re-implementation skipped sampling; source size differs |

**Comparability:** the diabetes data matches the paper's primary data
description, but the split, preprocessing, and surrogate implementation
differ. The heart Table 12 ProWRAS + LDA cell is **not comparable** because
ProWRAS was unavailable in that historical comparison; the new re-implementation follows the no-balancing path on these near-balanced heart splits. The tracked source has 70,000 rather than
approximately 50,000 rows. All values above are measured report/ledger values
or the paper's stated rounded claims; no missing metric is estimated.

## Introduction and Gaps in the Base Paper

Noor et al. (2023) introduce PaRSEL, a stacking approach with Passive Aggressive, Ridge, SGD, and XGBoost base learners and a LogitBoost meta-learner, alongside balancing and dimensionality-reduction comparisons. The paper's main data description (100,000 rows, eight predictors, and 91,500/8,500 class counts) matches the diabetes prediction dataset used here; the paper never says “diabetes.” The cardiovascular data is a separate track used for the paper's Table 12 comparison, and neither dataset is merged.

Several details needed for strict replication are unspecified, including the exact split ratio/seed, duplicate policy, outlier rules, and fully detailed LogitBoost implementation. The paper also reports recall inconsistently (about 67% versus 70%, with another method-specific value near 77%) and describes a tuned result near 98% accuracy together with 97% recall. These discrepancies are retained as limitations rather than resolved by test-set tuning.

### Problem Statement

The project addresses binary diabetes-risk prediction under a strongly
imbalanced class distribution. The objective is not simply high accuracy: the
minority class must be detected with an explicit precision/recall trade-off,
while repeated records, preprocessing, balancing, and threshold selection stay
isolated from the final test estimate. PaRSEL+ extends the base workflow by
testing stricter evaluation and decision-making procedures.

### Base-Paper Limitations

- The title says heart disease, while the primary data and target are diabetes.
- Algorithm 16 presents dimensionality reduction before the split. This is
	ambiguous and can allow test-derived transformation information; this project
	fits reducers on training data only.
- The approximately 91/9 test imbalance makes accuracy misleading and exposes
	the paper's relatively weak reported recall.
- Reported values are internally inconsistent, including recall around 67%
	versus 70% and the Table 4 narrative claiming roughly 98% accuracy with 97%
	recall.
- The paper does not describe threshold optimization, probability calibration,
	paired statistical testing, or confidence intervals.

## Methodology

### Phase 1: PaRSEL Baseline

The paper-faithful data variant retains all 100,000 rows. Its fixed seed-42 split assigns identical predictor tuples to one partition, preventing repeated records from crossing train/test. This is a deliberate deviation from a simple row-wise stratified split to meet the no-leakage requirement. It contains 79,999 training rows (73,199 negatives, 6,800 positives) and 20,001 original, imbalanced test rows (18,301 negatives, 1,700 positives; 8.50% positive). Random Over Sampling is applied to training data only and produces 73,199 examples per class (146,398 total), nine per class below the paper's 73,208 figure.

Two additional variants are reported separately: the 76,916/19,230 exact-deduplicated stratified split and the exact-deduplicated predictor-grouped split. The historical ROS pair is excluded because exact rows crossed its train/test boundary.

All encoders, train-fitted 1.5-IQR caps for age/BMI/HbA1c/glucose, scalers, reducers, samplers, OOF models, and tuning are learned inside training partitions only. PaRSEL meta-features are 5-fold stratified out-of-fold base-model scores. The meta-learner is scikit-learn `GradientBoostingClassifier(loss="log_loss")` configured as additive logistic boosting; it is a transparent surrogate, not canonical LogitBoost. Model-fit tasks run in killable child processes with a 600-second wall-clock limit; the parent records a failed row with a `timeout` reason if it terminates a child. Each Phase 1 run is checkpointed to `results/all_runs.csv`.

At the historical Phase 1 snapshot, the single isolated `smote-variants==1.0.1` wheel install completed with `--no-deps`, but import validation failed because `metric-learn` is absent. No retry or installation in the primary environment was made. ProWRAS, LoRAS, MWMOTE, and RWO were recorded unavailable in that snapshot. Current component availability and evaluated rows are reported separately below; ProWRAS and LoRAS are labelled re-implementations, not reference code.

### Phase 2: PaRSEL+ Proposal and progress

Completed extensions are E1 repeated-seed evaluation and paired significance; E2 validation-only threshold selection; E4 meta-learner comparison; E5 class/cost weighting versus available oversampling; E6 calibration; and E7 SHAP/subgroup analysis. E3 additional base learners/drop-one ablations and E8 independent Pima validation remain. E9 is optional and will not be built before analytical validation.

### Evaluation Methodology

The pipeline removes nulls before splitting, caps continuous outliers using
training-fitted 1.5-IQR bounds, encodes categories and scales numeric inputs
using training data only, and keeps identical predictor tuples together in the
primary split. Reducers and samplers are applied only after the split; samplers
operate on training partitions, and PaRSEL meta-features are out-of-fold base
predictions. The untouched test set is imbalanced and is used only for final
evaluation. Reported metrics include precision, recall, F1, specificity,
balanced accuracy, ROC-AUC, PR-AUC, and confusion counts.

## Baseline Reproduction vs. Paper

The primary held-out run uses the same 20,001 test rows for all Phase 1 configurations. At the default 0.5 decision threshold, the first untuned PaRSEL + ROS + no-reduction run obtained:

**Table 2. Diabetes Phase 1 baseline and final-model comparison against rounded paper claims.**

| Metric | Paper's reported claim | Phase 1 baseline | Final diabetes model | Assessment |
|---|---:|---:|---:|---|
| Accuracy | about 97% | 95.44% | 96.95% | Not reproduced exactly; configurations differ |
| F1 | about 80% | 72.31% | 78.64% | Partial numerical agreement; configurations differ |
| Precision | above 90% (often about 99%) | 74.72% | 96.90% | Partial numerical agreement; configurations differ |
| Recall | about 67–70% | 70.06% | 66.18% | Partial numerical agreement; configurations differ |
| ROC-AUC | about 98% | 96.07% | 97.10% | Not reproduced exactly; configurations differ |
| PR-AUC | Not clearly reported | 64.70% | 85.64% | Not comparable |

The final diabetes values in this headline table use the frozen max-F1 threshold. Its specificity is 99.80% and balanced accuracy is 82.99%; the baseline values are 97.80% and 83.93%. The test positive prevalence is 8.50%, so accuracy alone masks the precision/recall trade-off. The paper's confidence and metric inconsistencies prevent a claim of exact reproduction. The diabetes headline is the **reproduction of the paper's main tables (data matches the diabetes dataset)**, with the extension kept separately identified.

The separate three-draw, training-only randomized-search variant selected learning rate 0.1, depth 7, and 152 estimators. It scored 96.36% accuracy, 84.95% precision, 69.41% recall, 76.40% F1, 0.9713 ROC-AUC, and 0.8458 PR-AUC on the same test set. The paper's Table 4 narrative is for ProWRAS+LDA, whereas this tuned run is ROS/no reduction, so the numbers are not configuration-comparable. The untuned paper-parameter result remains the prespecified primary comparator.

## Proposed Improvements

PaRSEL+ will only be described as an improvement if it outperforms the prespecified Phase 1 baseline on the same test split and the E1 paired tests support that conclusion. Candidate mechanisms are threshold selection for screening recall, added base-model diversity, meta-learner alternatives, cost-sensitive learning, and calibration. Their hypotheses and outcomes will be added to `docs/decisions.md` one extension at a time.

## Ablation Study

**Partially complete.** E4, E5, and E6 cover meta-learning, imbalance strategy, and calibration; E7 covers SHAP and subgroup metrics. E3's expanded/drop-one base-layer comparison and E8 external validation remain. Every run retains its split, seed, model variant, metrics, timings, and status in `results/extension_results.csv`. Unavailable learners remain unavailable rather than being replaced without disclosure.

## Statistical Significance

### E1 Cross-Validated Evaluation

E1 is complete. It used five-fold stratified CV over five fixed seeds for the
standalone models and three fixed seeds for PaRSEL because its nested OOF stack
is substantially more expensive. The reported means are first averaged within
each seed, then summarized across seeds; the intervals are 95% t-based CIs. The
held-out test set was not used for CV fitting or model selection and was used
separately for the paired McNemar and DeLong tests.

**Table 3. E1 cross-validated performance means and 95% confidence intervals.**

| Model | Accuracy | Precision | Recall | F1 | ROC-AUC | PR-AUC |
|---|---|---|---|---|---|---|
| PaRSEL | 0.9672 +/- 0.0008 [0.9652, 0.9693] | 0.8935 +/- 0.0067 [0.8768, 0.9103] | 0.6981 +/- 0.0041 [0.6881, 0.7082] | 0.7836 +/- 0.0052 [0.7707, 0.7965] | 0.9741 +/- 0.0004 [0.9730, 0.9752] | 0.8480 +/- 0.0012 [0.8450, 0.8509] |
| PAC | 0.8774 +/- 0.0004 [0.8769, 0.8779] | 0.4010 +/- 0.0008 [0.4000, 0.4020] | 0.8949 +/- 0.0009 [0.8937, 0.8960] | 0.5538 +/- 0.0007 [0.5529, 0.5547] | 0.9611 +/- 0.0001 [0.9610, 0.9611] | 0.8038 +/- 0.0001 [0.8037, 0.8040] |
| Ridge | 0.8829 +/- 0.0003 [0.8825, 0.8832] | 0.4122 +/- 0.0006 [0.4115, 0.4129] | 0.8867 +/- 0.0008 [0.8858, 0.8877] | 0.5628 +/- 0.0005 [0.5621, 0.5635] | 0.9611 +/- 0.0000 [0.9611, 0.9612] | 0.8039 +/- 0.0001 [0.8038, 0.8041] |
| SGD | 0.8495 +/- 0.0370 [0.8036, 0.8955] | 0.3892 +/- 0.0789 [0.2913, 0.4871] | 0.8569 +/- 0.0739 [0.7651, 0.9486] | 0.5147 +/- 0.0482 [0.4548, 0.5746] | 0.9479 +/- 0.0066 [0.9398, 0.9560] | 0.7438 +/- 0.0185 [0.7208, 0.7668] |
| XGBoost | 0.9082 +/- 0.0009 [0.9071, 0.9094] | 0.4794 +/- 0.0027 [0.4761, 0.4828] | 0.9203 +/- 0.0006 [0.9196, 0.9211] | 0.6304 +/- 0.0024 [0.6274, 0.6334] | 0.9784 +/- 0.0001 [0.9783, 0.9785] | 0.8850 +/- 0.0003 [0.8846, 0.8853] |
| Logistic regression | 0.8851 +/- 0.0004 [0.8846, 0.8857] | 0.4171 +/- 0.0009 [0.4160, 0.4183] | 0.8834 +/- 0.0009 [0.8822, 0.8845] | 0.5667 +/- 0.0007 [0.5658, 0.5676] | 0.9619 +/- 0.0001 [0.9618, 0.9620] | 0.8113 +/- 0.0001 [0.8111, 0.8114] |

Held-out paired comparisons against PaRSEL:

**Table 4. E1 paired held-out comparisons against the PaRSEL baseline.**

| Alternative | McNemar p | DeLong p | Verdict |
|---|---:|---:|---|
| PAC | 1.27e-200 | 0.00666 | Mixed: PaRSEL has better accuracy/F1/ranking, PAC has higher recall; no universal improvement claim |
| Ridge | 6.31e-188 | 0.00864 | Mixed: PaRSEL has better accuracy/F1/ranking, Ridge has higher recall; no universal improvement claim |
| SGD | 5.27e-321 | 2.42e-27 | Mixed: PaRSEL has better accuracy/F1/ranking, SGD has higher recall; no universal improvement claim |
| XGBoost | 1.44e-99 | 3.03e-44 | Mixed: PaRSEL has better accuracy/F1/PR-AUC, XGBoost has higher recall and ROC-AUC; no universal improvement claim |
| Logistic regression | 9.49e-181 | 0.02598 | Mixed: PaRSEL has better accuracy/F1/PR-AUC, logistic regression has higher recall; no universal improvement claim |

All paired p-values are below 0.05, so these differences are statistically
detectable on the held-out set, but significance does not decide which clinical
operating point is preferable. PaRSEL+ is therefore not claimed to improve all
metrics; the principal trade-off is stronger precision/F1/ranking versus lower
recall than the standalone screening-oriented models.

## E1 Verification

The append-only E1 file contains 194 rows: one runtime-plan row, 140 CV-fold
rows, 48 metric summaries, and five paired held-out rows. There are no duplicate
run keys and all executable rows completed successfully.

### E4 Meta-Learner Comparison

E4 reused shared out-of-fold base predictions, so the three meta-learners did
not refit the base layer separately. It used three seeds with five folds per
seed. The intervals below are 95% t-based CIs across the three seed-level
results and are the primary E4 evidence. The held-out comparison uses one
fixed untouched test split, exactly the same ROS/no-reduction PaRSEL baseline
run used in E1.

**Table 5. E4 cross-validated meta-learner performance means and 95% confidence intervals.**

| Meta-learner | Accuracy | Precision | Recall | F1 | ROC-AUC | PR-AUC |
|---|---|---|---|---|---|---|
| LogitBoost-style | 0.9718 +/- 0.0002 [0.9712, 0.9723] | 0.9641 +/- 0.0028 [0.9570, 0.9712] | 0.6935 +/- 0.0023 [0.6877, 0.6993] | 0.8067 +/- 0.0017 [0.8025, 0.8110] | 0.9813 +/- 0.0004 [0.9802, 0.9824] | 0.8931 +/- 0.0033 [0.8849, 0.9012] |
| Logistic regression | 0.9665 +/- 0.0001 [0.9662, 0.9669] | 0.8442 +/- 0.0010 [0.8417, 0.8467] | 0.7437 +/- 0.0006 [0.7422, 0.7451] | 0.7908 +/- 0.0007 [0.7889, 0.7926] | 0.9775 +/- 0.0001 [0.9773, 0.9776] | 0.8799 +/- 0.0002 [0.8795, 0.8803] |
| Weighted average | 0.9548 +/- 0.0001 [0.9545, 0.9551] | 0.7391 +/- 0.0019 [0.7345, 0.7437] | 0.7240 +/- 0.0018 [0.7195, 0.7285] | 0.7314 +/- 0.0002 [0.7310, 0.7319] | 0.9665 +/- 0.0000 [0.9664, 0.9666] | 0.8254 +/- 0.0000 [0.8253, 0.8255] |

**Table 6. E4 paired held-out meta-learner comparisons.**

| Meta-learner | McNemar p | DeLong p | Verdict vs. PaRSEL baseline |
|---|---:|---:|---|
| LogitBoost-style | 9.60e-40 | 6.49e-37 | Mixed: better accuracy, precision, F1, ROC-AUC and PR-AUC, but worse recall; no universal improvement claim |
| Logistic regression | 1.13e-19 | 7.45e-35 | Better on the measured held-out accuracy, precision, recall, F1, ROC-AUC and PR-AUC; both paired tests are significant |
| Weighted average | 0.330 | 0.457 | No significant difference by either paired test; no improvement claim |

The held-out test comparison is a single fixed split; the cross-validated
intervals above are the primary evidence for E4 stability. No E4 improvement is
claimed where a paired p-value is at least 0.05.

### E5 Imbalance Handling

E5 compared class weighting, ROS, and SMOTE with both the LogitBoost-style and
logistic-regression meta-learners. Resampling occurred inside each training CV
fold only. Three seeds and five folds were used per configuration; intervals
are 95% t-based CIs across seed-level metric means. Paired tests use the same
single untouched test split and Phase 1 PaRSEL baseline predictions.

**Table 7. E5 cross-validated imbalance-strategy performance means and 95% confidence intervals.**

| Strategy / meta-learner | Accuracy | Precision | Recall | F1 | ROC-AUC | PR-AUC |
|---|---|---|---|---|---|---|
| Class weight / LogitBoost-style | 0.9719 +/- 0.0002 [0.9714, 0.9725] | 0.9653 +/- 0.0016 [0.9613, 0.9694] | 0.6948 +/- 0.0028 [0.6879, 0.7016] | 0.8080 +/- 0.0018 [0.8036, 0.8124] | 0.9812 +/- 0.0001 [0.9809, 0.9816] | 0.8950 +/- 0.0010 [0.8925, 0.8975] |
| Class weight / Logistic regression | 0.9666 +/- 0.0001 [0.9663, 0.9668] | 0.8443 +/- 0.0011 [0.8416, 0.8470] | 0.7437 +/- 0.0006 [0.7421, 0.7453] | 0.7908 +/- 0.0007 [0.7892, 0.7925] | 0.9776 +/- 0.0001 [0.9775, 0.9777] | 0.8804 +/- 0.0003 [0.8797, 0.8811] |
| ROS / LogitBoost-style | 0.9718 +/- 0.0002 [0.9712, 0.9723] | 0.9641 +/- 0.0028 [0.9570, 0.9712] | 0.6935 +/- 0.0023 [0.6877, 0.6993] | 0.8067 +/- 0.0017 [0.8025, 0.8110] | 0.9813 +/- 0.0004 [0.9802, 0.9824] | 0.8931 +/- 0.0033 [0.8849, 0.9012] |
| ROS / Logistic regression | 0.9665 +/- 0.0001 [0.9662, 0.9669] | 0.8442 +/- 0.0010 [0.8417, 0.8467] | 0.7437 +/- 0.0006 [0.7422, 0.7451] | 0.7908 +/- 0.0007 [0.7889, 0.7926] | 0.9775 +/- 0.0001 [0.9773, 0.9776] | 0.8799 +/- 0.0002 [0.8795, 0.8803] |
| SMOTE / LogitBoost-style | 0.9729 +/- 0.0001 [0.9727, 0.9731] | 0.9881 +/- 0.0014 [0.9846, 0.9917] | 0.6895 +/- 0.0021 [0.6842, 0.6948] | 0.8122 +/- 0.0010 [0.8097, 0.8147] | 0.9790 +/- 0.0001 [0.9787, 0.9793] | 0.8892 +/- 0.0009 [0.8871, 0.8913] |
| SMOTE / Logistic regression | 0.9702 +/- 0.0003 [0.9694, 0.9710] | 0.9227 +/- 0.0038 [0.9134, 0.9321] | 0.7088 +/- 0.0006 [0.7074, 0.7102] | 0.8017 +/- 0.0017 [0.7974, 0.8060] | 0.9754 +/- 0.0001 [0.9751, 0.9757] | 0.8770 +/- 0.0002 [0.8765, 0.8774] |

**Table 8. E5 paired held-out comparisons by strategy and meta-learner.**

| Strategy / meta-learner | Test precision | Test recall | Test F1 | McNemar p | DeLong p | Verdict vs. baseline |
|---|---:|---:|---:|---|
| Class weight / LogitBoost-style | 94.42% | 66.65% | 78.14% | 1.57e-38 | 3.29e-35 | Mixed: higher precision/F1 and ranking, lower recall |
| Class weight / Logistic regression | 83.84% | 72.94% | 78.01% | 1.10e-19 | 4.32e-35 | Better on measured accuracy, precision, recall, F1 and ranking; significant paired differences |
| ROS / LogitBoost-style | 94.70% | 66.24% | 77.95% | 9.60e-40 | 6.49e-37 | Mixed: higher precision/F1 and ranking, lower recall |
| ROS / Logistic regression | 83.48% | 72.82% | 77.79% | 1.13e-19 | 7.45e-35 | Better on measured accuracy, precision, recall, F1 and ranking; significant paired differences |
| SMOTE / LogitBoost-style | 97.66% | 66.35% | 79.02% | 1.37e-45 | 3.06e-17 | Mixed: higher precision/F1, lower recall; ROC-AUC/PR-AUC lower than baseline |
| SMOTE / Logistic regression | 90.55% | 69.35% | 78.55% | 9.71e-33 | 2.31e-18 | Mixed: higher F1 and PR-AUC, lower recall and ROC-AUC |

All paired tests here have p < 0.05, but conclusions remain metric-specific;
statistical significance does not make a strategy universally superior. The
CV intervals are the primary stability evidence, while the held-out comparison
uses a single fixed test split.

### E2 Threshold Operating Points

E2 selected thresholds on a group-safe validation partition cut from the
training split only. The selected thresholds were then frozen and evaluated
once on the untouched 20,001-row test set. The default row below was recomputed
from the cached test scores without refitting.

**Table 9. E2 frozen threshold operating points on the held-out diabetes test set.**

| Operating point | Frozen threshold | Precision | Recall | F1 | Specificity | Balanced accuracy | Confusion matrix [TN, FP, FN, TP] |
|---|---:|---:|---:|---:|---:|---:|---|
| Default baseline | 0.500000 | 74.72% | 70.06% | 72.31% | 97.80% | 83.93% | [17,898, 403, 509, 1,191] |
| Validation max-F1 | 0.613937 | 76.46% | 68.76% | 72.41% | 98.03% | 83.40% | [17,941, 360, 531, 1,169] |
| Validation recall >= 0.90 | 0.081557 | 46.49% | 88.88% | 61.05% | 90.50% | 89.69% | [16,562, 1,739, 189, 1,511] |

Max-F1 thresholding produced no meaningful gain over the 72.31% baseline F1:
it reached 72.41% while recall fell from 70.06% to 68.76%. The recall-target
variant improved recall by 18.82 percentage points but reduced precision by
28.23 points and F1 by 11.26 points. It generated 1,336 additional false
alarms for 320 additional true positives, about 4.2 false alarms per additional
case caught. The validation target of 0.90 recall was not fully preserved on the
test set (88.88%). These are operating-point trade-offs, not an overall model
improvement. Because ROS changes the training class prior and the probabilities
are uncalibrated, the best-F1 threshold being 0.61 should not be interpreted as
a calibrated risk probability; calibration is a later PaRSEL+ stage.

### Phase 1 Reducer and Sampler Results

Primary Phase 1 runs use the paper-faithful 79,999/20,001 split, train-only
preprocessing and balancing, seed 42, and the paper-parameter PaRSEL surrogate.
The table reports key rows needed to assess the paper's rounded claims.

**Table 10. Phase 1 sampler and reducer results compared with the paper.**

| Configuration | Paper accuracy / precision / recall / F1 | Ours accuracy / precision / recall / F1 | Verdict |
|---|---|---|---|
| ROS, no reduction | 97% / about 99% / about 67-70% / about 80% | 95.44% / 74.72% / 70.06% / 72.31% | Not reproduced; split and preprocessing differ |
| ROS + RFE | 97% / about 99% / about 67-70% / about 80% | 95.44% / 74.72% / 70.06% / 72.31% | Same as baseline because RFE retained all 8 features |
| SMOTE + RFE | 97% / about 99% / about 77% / about 80% | 96.77% / 91.49% / 68.29% / 78.21% | Partially reproduced; recall differs |
| ADASYN + RFE | 97% / about 99% / about 67% / about 81% | 96.73% / 91.05% / 68.24% / 78.01% | Partially reproduced; accuracy/F1 near, precision/recall split differs |
| ROS + LDA | 97% / about 99% / about 67-70% / about 80% | 90.16% / 43.83% / 56.00% / 49.17% | Not reproduced; one-component LDA loses useful signal in this setup |

The RFE v3 fit selected all 8 predictors under ROS, SMOTE, and ADASYN. Thus,
the ROS RFE equality with the no-reduction result is expected and is not a
mislabelled baseline. The earlier v2 rows remain in the append-only log as
failed evidence: the imputer received a zero-row validation frame. The v3 path
uses an actual training row to establish the transformed input shape.

Corrected RFE v3 held-out paired checks compare the PaRSEL stack with its
standalone LogitBoost-style surrogate on the same test rows:

**Table 11. Paired stack-versus-surrogate tests for corrected RFE runs.**

| Sampler | Selected features | McNemar p | DeLong p | Interpretation |
|---|---|---:|---:|---|
| SMOTE | all 8 predictors | 0.234 | 1.30e-7 | No detectable difference in binary errors; surrogate ROC-AUC is higher (0.9755 vs. 0.9705) |
| ADASYN | all 8 predictors | 0.490 | 3.20e-7 | No detectable difference in binary errors; surrogate ROC-AUC is higher (0.9741 vs. 0.9693) |

The McNemar results do not support ranking accuracy or binary predictions.
DeLong does find higher surrogate ROC-AUC on this one test split. The small
F1 differences are descriptive; no paired F1 significance test was run. The
paired p-values and RFE feature metadata are also saved in
`results/phase1_rfe_paired_tests.csv`.

Phase 1 integrity checks use `results/all_runs.csv`. The log has 142 rows
(93 `ok`, 49 `failed`); the Phase 1 baseline subset has 126 rows (77 `ok`, 49
`failed`). All 49 keyed failures have a reason, including the RFE v2 bug,
unavailable specialized samplers, and the interrupted ROS+FA PaRSEL fit. The
24 RFE v3 rows have unique keys (18 `ok`, 6 unavailable-sampler failures).
There are two duplicated key groups: a repeated LDA diagnostic key and the
FA2 surrogate row repeated during an interrupted/restarted sweep. These remain
visible in the append-only log. ProWRAS, LoRAS, MWMOTE, and RWOS were unavailable
because the optional package import lacked `metric-learn`; no substitute was
used.
Borderline-SMOTE+RFE was skipped after time-boxing the priority grid; no result
is claimed for that cell.

The 49 failed rows break down by recorded cause as follows:

**Table 12. Phase 1 failed rows grouped by recorded cause.**

| Failure cause | Rows | Handling |
|---|---:|---|
| RFE empty-validation bug (`shape=(0, 6)`) | 18 | Preserved as failed; corrected reruns use v3 keys |
| Specialized sampler unavailable (`smote-variants` import failure) | 30 | Marked unavailable; no substitute used |
| Interrupted Factor Analysis PaRSEL stack | 1 | Timed out without checkpoint; no result inferred |

### Factor Analysis Time-boxed Check

The earlier ROS+FA PaRSEL stack exceeded ten minutes and was interrupted, so
there is no PaRSEL conclusion for that configuration. The bounded follow-up
fits the five standalone models only (PAC, Ridge, SGD, XGBoost, and the
LogitBoost-style surrogate), on explicitly scaled features, with ROS and 2, 4,
and 6 FA components. Accuracy by model and component count is:

**Table 13. Standalone Factor Analysis results by component count.**

| Standalone model | 2 components | 4 components | 6 components |
|---|---:|---:|---:|
| PAC | 77.19% | 87.96% | 88.49% |
| Ridge | 77.46% | 88.87% | 89.05% |
| SGD | 48.92% | 76.24% | 73.43% |
| XGBoost | 78.09% | 88.04% | 89.07% |
| LogitBoost-style surrogate | 81.16% | 90.09% | 91.17% |

SGD accuracy with two FA components is 48.92%; the other standalone models do
not show a comparable collapse. The FA verdict is **partially reproduced: SGD
at 2 components only**. This is not a like-for-like PaRSEL comparison; the
previous ROS+FA PaRSEL stack timed out. Test scores and predictions are in
`results/phase1_fa_predictions.csv`.

### E6 Probability Calibration

E6 used E2's training-derived validation scores to fit Platt (sigmoid) and
isotonic calibrators, then evaluated once on the fixed held-out test scores.
Thresholds were reselected on validation scores after calibration.

**Table 14. E6 held-out calibration metrics and threshold comparisons.**

| Calibration | Test Brier score | Max-F1 threshold / F1 | Recall-target threshold / recall / precision | Verdict vs. E2 |
|---|---:|---|---|---|
| E2 uncalibrated | 0.03889 | 0.61394 / 72.41% | 0.08156 / 88.88% / 46.49% | Reference |
| Platt | 0.03976 | 0.62368 / 72.41% | 0.02882 / 88.88% / 46.49% | No Brier improvement; selected predictions unchanged |
| Isotonic | 0.03749 | 0.44231 / 72.41% | 0.10897 / 89.24% / 45.60% | Brier improves by 0.00140; max-F1 predictions unchanged |

Reliability diagrams and threshold details are saved in `results/e6_*`.
Isotonic calibration modestly improves Brier score but does not improve the
selected max-F1 operating point. These point estimates use one held-out split;
no interval or paired significance test was saved for the Brier differences,
so they are descriptive and do not establish a calibration improvement.

## Final Diabetes Model and Frozen Thresholds

The final configuration was selected using saved E1/E4/E5 training-side CV
evidence only: mean F1 0.8122 (95% t CI 0.8097–0.8147) for SMOTE plus the
gradient-boosting LogitBoost-style meta-learner. RFE retained all eight input
features and is treated as no reduction. Isotonic calibration was not selected
because the available E6 evidence did not provide a candidate-matched
training-only CV comparison. The saved artifact is a SMOTE-resampled PaRSEL
stack with PAC, Ridge, SGD, and XGBoost base models and a gradient-boosting
surrogate meta-learner; this is a full four-base stack, not a standalone
surrogate.

The max-F1 default threshold was frozen at 0.586495 on the group-safe
validation partition within training. The screening threshold was 0.108906,
the highest validation threshold satisfying recall >= 0.90. The app defaults
to max-F1 because it is the F1-selected operating point; the screening point
is an explicit high-recall alternative. Both thresholds were set before the
untouched test evaluation. Scores are uncalibrated.

**Table 15. Final diabetes model held-out metrics at both frozen thresholds.**

| Operating point | Threshold | Accuracy | Precision | Recall | F1 | Specificity | Balanced accuracy | ROC-AUC | PR-AUC | Brier | Confusion [TN, FP, FN, TP] |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| Final max-F1 (default) | 0.586495 | 0.969452 | 0.968992 | 0.661765 | 0.786438 | 0.998033 | 0.829899 | 0.970952 | 0.856374 | 0.025486 | [18,265, 36, 575, 1,125] |
| Final validation recall >= 0.90 | 0.108906 | 0.915154 | 0.500507 | 0.870588 | 0.635602 | 0.919294 | 0.894941 | 0.970952 | 0.856374 | 0.025486 | [16,824, 1,477, 220, 1,480] |

The validation recall target was not preserved on test: recall was 87.06% at
the screening threshold. Compared with the Phase 1 baseline, the final model
has higher precision and F1 at max-F1 but lower recall and balanced accuracy;
the paired tests detect a difference, so the evidence is a metric trade-off,
not categorical superiority.

**Table 16. Paired comparison of the final diabetes model with the baseline thresholds.**

| Test operating point | Threshold | Precision | Recall | F1 | McNemar p vs final max-F1 | DeLong p vs final max-F1 |
|---|---:|---:|---:|---:|---:|---:|
| Phase 1 baseline default | 0.500000 | 0.747177 | 0.700588 | 0.723133 | 7.69e-41 | 1.39e-19 |
| Phase 1 baseline own max-F1 | 0.613937 | 0.764552 | 0.687647 | 0.724063 | 1.40e-38 | 1.39e-19 |

These comparisons reuse each model's single saved score vector and the same
untouched test rows. The baseline's own max-F1 threshold is included to show
that the comparison does not depend on leaving the baseline at 0.5.

## E7: SHAP and Subgroup Metrics

SHAP `PermutationExplainer` summarized 500 deterministic held-out test rows;
its background came from 50 training rows. Categorical inputs were passed
through the fitted encoder and the SHAP wrapper was checked against the saved
pipeline's predictions. Summary, waterfall, and age-dependence plots are in
`docs/figures/`. Subgroup metrics below are descriptive calculations from the
same one-time test prediction file, not new model fits or threshold selection.

![Figure 1. E7 SHAP summary plot from the 500-row held-out sample.](figures/e7_shap_summary.png)

![Figure 2. E7 SHAP waterfall explanation for one held-out example.](figures/e7_shap_waterfall.png)

![Figure 3. E7 SHAP dependence plot for age.](figures/e7_shap_dependence_age.png)

**Table 17. E7 subgroup metrics by gender and age band at both operating thresholds.**

| Threshold | Group | n / positives / negatives | Precision | Recall | F1 | False-positive rate |
|---|---|---:|---:|---:|---:|---:|
| max-F1 | Female | 11,685 / 894 / 10,791 | 0.9603 | 0.6756 | 0.7932 | 0.0023 |
| max-F1 | Male | 8,313 / 806 / 7,507 | 0.9793 | 0.6464 | 0.7788 | 0.0015 |
| max-F1 | Other | 3 / 0 / 3 | 0.0000 | 0.0000 | 0.0000 | 0.0000 |
| max-F1 | under 40 | 9,109 / 146 / 8,963 | 0.8990 | 0.6096 | 0.7265 | 0.0011 |
| max-F1 | age 40–59 | 5,942 / 599 / 5,343 | 0.9747 | 0.6444 | 0.7759 | 0.0019 |
| max-F1 | age 60+ | 4,950 / 955 / 3,995 | 0.9760 | 0.6806 | 0.8020 | 0.0040 |
| screening | Female | 11,685 / 894 / 10,791 | 0.5003 | 0.8725 | 0.6360 | 0.0722 |
| screening | Male | 8,313 / 806 / 7,507 | 0.5007 | 0.8685 | 0.6352 | 0.0930 |
| screening | Other | 3 / 0 / 3 | 0.0000 | 0.0000 | 0.0000 | 0.0000 |
| screening | under 40 | 9,109 / 146 / 8,963 | 0.7239 | 0.6644 | 0.6929 | 0.0041 |
| screening | age 40–59 | 5,942 / 599 / 5,343 | 0.5112 | 0.8013 | 0.6242 | 0.0859 |
| screening | age 60+ | 4,950 / 955 / 3,995 | 0.4793 | 0.9455 | 0.6361 | 0.2456 |

At the screening threshold, false-positive rate and recall vary by age band:
the 60+ group has 24.56% FPR and 94.56% recall, while the under-40 group has
0.41% FPR and 66.44% recall. The three-row “Other” gender category has no
positive cases and is far too small for a meaningful subgroup conclusion.
These are single-split descriptive disparities, not evidence of causation or
clinical fairness. The full counts and both operating points are in
`results/e7_subgroup_metrics.csv`.

## Heart-Disease Extension: Table 12 Evaluation

This is a distinct extension of the diabetes reproduction. It uses only the
tracked `data/cardio_train.csv` source with target `cardio`; no cleaned,
merged, or glucose-derived-label file is used. The source audit, including the
tracked commit, both file hashes, row/feature counts, class balance, null and
duplicate checks, and plausibility flags, is in
[`docs/heart_data_audit.md`](heart_data_audit.md). The source has 70,000 rows
and 11 predictors, while Table 12 describes approximately 50,000 examples and
11 features. We retain all source rows because Table 12 does not specify a
subsampling rule. Age is converted from days to years in derived split files;
the raw tracked file remains unchanged.

The `heart_cardio` split is stratified 80/20 with seed 42. Numeric clipping
bounds are fit on training rows only, as are categorical encoders, scalers,
LDA, RFE, and models. The paper-style grid follows split → train-fitted
reduction → training-only balancing (when needed) → fit → untouched test
evaluation. The stack uses the Table 2 base-model settings and a documented
gradient-boosting LogitBoost-style surrogate. It is evaluated alongside PAC,
Ridge, SGD, XGBoost, and that surrogate as standalone classifiers, for no
reduction, LDA, and RFE. RFE selects eight of the sixteen encoded inputs.

The source has 35,021 negative and 34,979 positive labels. Its train and test
class gaps are both below 1%, so ROS, SMOTE, and ADASYN are skipped under the
predeclared no-op rule; no balancing benefit is claimed. In this historical
ledger, ProWRAS was marked unavailable after the package import failed. Those
statuses remain unchanged. The later labelled re-implementation rows are in
`results/component_experiments.csv`; their heart sampling was skipped too,
so they do not evaluate an active ProWRAS balancing effect. The historical
grid and unavailable cells remain in `results/heart_experiments.csv`; 12 initial
exploratory rows that did apply resampling are preserved but explicitly
superseded and excluded from comparisons.

### Paper-style results

The full append-only grid is in `results/heart_experiments.csv`. The Table 2
model/sampler/reducer grid has 54 corrected paper-style rows, all successful;
18 ProWRAS model/reducer cells are recorded unavailable. Because the source is already balanced, ROS, SMOTE, and
ADASYN were skipped by the same predeclared no-op rule; therefore, the
three sampler labels have identical measurements for each model/reducer.
Tables below show one row per model and reducer. Confusion matrices use
`[TN, FP, FN, TP]` at threshold 0.5.

#### No reduction

**Table 18. Heart-track paper-style results without dimensionality reduction.**

| Model | Accuracy | Precision | Recall | F1 | Specificity | Balanced accuracy | ROC-AUC | PR-AUC | Brier | Confusion |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| LogitBoost-style surrogate | 0.7266 | 0.7458 | 0.6870 | 0.7152 | 0.7661 | 0.7265 | 0.7908 | 0.7746 | 0.1857 | [5,366, 1,638, 2,190, 4,806] |
| PAC | 0.7205 | 0.7643 | 0.6372 | 0.6950 | 0.8037 | 0.7205 | 0.7839 | 0.7647 | 0.1909 | [5,629, 1,375, 2,538, 4,458] |
| PaRSEL stack | 0.7255 | 0.7448 | 0.6857 | 0.7140 | 0.7653 | 0.7255 | 0.7913 | 0.7745 | 0.1852 | [5,360, 1,644, 2,199, 4,797] |
| Ridge | 0.7217 | 0.7537 | 0.6582 | 0.7027 | 0.7851 | 0.7217 | 0.7854 | 0.7662 | 0.2079 | [5,499, 1,505, 2,391, 4,605] |
| SGD | 0.7071 | 0.7212 | 0.6745 | 0.6971 | 0.7396 | 0.7071 | 0.7713 | 0.7550 | 0.2485 | [5,180, 1,824, 2,277, 4,719] |
| XGBoost | 0.7301 | 0.7544 | 0.6820 | 0.7164 | 0.7783 | 0.7301 | 0.7974 | 0.7834 | 0.1825 | [5,451, 1,553, 2,225, 4,771] |

#### LDA reduction

**Table 19. Heart-track paper-style results with LDA reduction.**

| Model | Accuracy | Precision | Recall | F1 | Specificity | Balanced accuracy | ROC-AUC | PR-AUC | Brier | Confusion |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| LogitBoost-style surrogate | 0.7198 | 0.7284 | 0.7004 | 0.7141 | 0.7391 | 0.7198 | 0.7791 | 0.7583 | 0.1907 | [5,177, 1,827, 2,096, 4,900] |
| PAC | 0.7219 | 0.7618 | 0.6454 | 0.6988 | 0.7984 | 0.7219 | 0.7854 | 0.7662 | 0.1900 | [5,592, 1,412, 2,481, 4,515] |
| PaRSEL stack | 0.7152 | 0.7257 | 0.6914 | 0.7081 | 0.7390 | 0.7152 | 0.7737 | 0.7506 | 0.1941 | [5,176, 1,828, 2,159, 4,837] |
| Ridge | 0.7217 | 0.7537 | 0.6582 | 0.7027 | 0.7851 | 0.7217 | 0.7854 | 0.7662 | 0.2079 | [5,499, 1,505, 2,391, 4,605] |
| SGD | 0.7034 | 0.6673 | 0.8105 | 0.7319 | 0.5964 | 0.7034 | 0.7854 | 0.7662 | 0.2495 | [4,177, 2,827, 1,326, 5,670] |
| XGBoost | 0.7227 | 0.7376 | 0.6910 | 0.7135 | 0.7544 | 0.7227 | 0.7839 | 0.7641 | 0.1884 | [5,284, 1,720, 2,162, 4,834] |

#### RFE reduction

RFE kept 8 of 16 encoded inputs in every fitted RFE run.

**Table 20. Heart-track paper-style results with RFE reduction.**

| Model | Accuracy | Precision | Recall | F1 | Specificity | Balanced accuracy | ROC-AUC | PR-AUC | Brier | Confusion |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| LogitBoost-style surrogate | 0.7255 | 0.7439 | 0.6874 | 0.7145 | 0.7636 | 0.7255 | 0.7878 | 0.7679 | 0.1867 | [5,348, 1,656, 2,187, 4,809] |
| PAC | 0.7204 | 0.7658 | 0.6346 | 0.6941 | 0.8061 | 0.7204 | 0.7841 | 0.7652 | 0.1909 | [5,646, 1,358, 2,556, 4,440] |
| PaRSEL stack | 0.7256 | 0.7397 | 0.6955 | 0.7170 | 0.7556 | 0.7256 | 0.7895 | 0.7717 | 0.1861 | [5,292, 1,712, 2,130, 4,866] |
| Ridge | 0.7209 | 0.7526 | 0.6578 | 0.7020 | 0.7840 | 0.7209 | 0.7848 | 0.7648 | 0.2081 | [5,491, 1,513, 2,394, 4,602] |
| SGD | 0.6419 | 0.6352 | 0.6657 | 0.6501 | 0.6181 | 0.6419 | 0.6920 | 0.6970 | 0.2490 | [4,329, 2,675, 2,339, 4,657] |
| XGBoost | 0.7300 | 0.7512 | 0.6874 | 0.7179 | 0.7726 | 0.7300 | 0.7957 | 0.7778 | 0.1831 | [5,411, 1,593, 2,187, 4,809] |

#### Table 12 comparison

**Table 21. Heart Table 12 values and closest measured comparisons.**

| Configuration | Accuracy | Precision | Recall | F1 | Verdict |
|---|---:|---:|---:|---|
| Noor et al. Table 12: ProWRAS + LDA | 98% | 94% | 97% | 95% | Historical comparison: reference implementation unavailable then; source has 70,000 rather than approximately 50,000 rows. The later re-implementation skipped heart sampling. |
| Closest available: PaRSEL + LDA, samplers skipped as no-ops | 71.52% | 72.57% | 69.14% | 70.81% | Not reproduced numerically; this is not the ProWRAS configuration. |
| Final selected surrogate + RFE, max-F1 threshold | 70.53% | 67.08% | 80.57% | 73.21% | Not a configuration-matched comparison. |

The reported Table 12 ProWRAS + LDA values are not reproduced by the available
PaRSEL + LDA no-op comparison. The exact paper cell is **not comparable**
because the reference implementation was unavailable for that historical run and the source size differs. The later re-implementation follows the no-balancing path; its measured rows are reported separately above. The full
metrics and confusion matrices for every available configuration are in the
CSV ledger.

### Final heart model

Final model selection compared 18 train-only CV candidates using stratified
3-fold CV inside the training split; the selection score was mean F1 at score threshold 0.5. The
CV ranking is:

**Table 22. Training-only CV ranking used to select the final heart model.**

| Model | Reducer | Mean CV F1 | Fold SD |
|---|---|---:|---:|
| XGBoost | RFE | 0.7243 | 0.0062 |
| XGBoost | LDA | 0.7230 | 0.0054 |
| XGBoost | none | 0.7222 | 0.0070 |
| PaRSEL | RFE | 0.7200 | 0.0041 |
| LogitBoost_surrogate | RFE | 0.7192 | 0.0063 |
| PaRSEL | none | 0.7177 | 0.0043 |
| LogitBoost-style surrogate | none | 0.7172 | 0.0061 |
| LogitBoost-style surrogate | LDA | 0.7171 | 0.0054 |
| Ridge | LDA | 0.7080 | 0.0039 |
| Ridge | none | 0.7080 | 0.0040 |
| Ridge | RFE | 0.7079 | 0.0051 |
| PAC | LDA | 0.7016 | 0.0042 |
| PaRSEL | LDA | 0.7013 | 0.0284 |
| PAC | none | 0.6987 | 0.0046 |
| PAC | RFE | 0.6970 | 0.0040 |
| SGD | LDA | 0.6413 | 0.1681 |
| SGD | none | 0.6367 | 0.0141 |
| SGD | RFE | 0.6327 | 0.0339 |

The top-ranked XGBoost + RFE candidate exceeded the 600-second limit during
its full-training fit and was killed. XGBoost + LDA timed out on full training;
XGBoost without reduction and PaRSEL + RFE timed out on their validation fits.
These failed attempts are preserved in the CSV. The selected heart model is
**LogitBoost-style surrogate + RFE**, the next highest-CV-F1 configuration
whose validation and full-training fits completed within the limit. Thus the
final model is a standalone surrogate with RFE, not the full PaRSEL stack.
Its selection evidence is `Selected heart configuration: LogitBoost_surrogate + RFE; mean CV F1 0.7192`.

Max-F1 and screening thresholds were frozen on the validation partition from
training only. The app defaults to max-F1 because it maximizes validation F1;
the screening choice uses the highest threshold achieving at least 0.90
validation recall.

**Table 23. Final heart model held-out metrics at both frozen thresholds.**

| Operating point | Threshold | Accuracy | Precision | Recall | F1 | Specificity | Balanced accuracy | ROC-AUC | PR-AUC | Brier | Confusion [TN, FP, FN, TP] |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| Final max-F1 (default) | 0.369733 | 0.705286 | 0.670752 | 0.805746 | 0.732078 | 0.604940 | 0.705343 | 0.787826 | 0.767932 | 0.186716 | [4,237, 2,767, 1,359, 5,637] |
| Final validation recall >= 0.90 | 0.258559 | 0.652500 | 0.601874 | 0.899800 | 0.721283 | 0.405483 | 0.652641 | 0.787826 | 0.767932 | 0.186716 | [2,840, 4,164, 701, 6,295] |

The validation recall target was not preserved on test: screening recall was
89.98%. The final model's 70.53% accuracy is well below Table 12's reported
98%. Plausible, unisolated reasons include the 70,000-row source versus the
paper's approximate 50,000, unavailable ProWRAS, train-only preprocessing and
reducer fitting, and differences in the paper's incompletely specified split
and implementation. These factors are not proven causes. No test-driven
tuning was done. The final test was evaluated once after saving the frozen
pipeline; its predictions and both threshold rows are stored in
`results/heart_model_test_predictions.csv` and
`results/heart_experiments.csv`.

### Effect of data cleaning

`clean_v1` is a separate, pre-registered cleaning comparison, not a reproduction
of Table 12. Its fixed rules are in `docs/cleaning_rules_v1.md` and their JSON
SHA-256 is `bafc8c1d87cd18f4b9d12e6c28d88239513f61b1df2273eb1649efaacbd091d1`.
The constants drop missing values, exact 12-column duplicates excluding `id`,
out-of-range systolic/diastolic pressure, non-positive pulse-pressure ordering,
out-of-range height/weight, and BMI outside 12--60. No percentile trimming is
part of this version.

| Rule | Removed in order | Removed alone | Rows remaining |
|---|---:|---:|---:|
| R1 missing values | 0 | 0 | 70,000 |
| R2 exact duplicates | 24 | 24 | 69,976 |
| R3 `ap_hi` 70--250 | 229 | 229 | 69,747 |
| R4 `ap_lo` 40--150 | 1,017 | 1,034 | 68,730 |
| R5 `ap_hi > ap_lo` | 88 | 1,236 | 68,642 |
| R6 height 120--220 | 50 | 53 | 68,592 |
| R7 weight 30--200 | 6 | 7 | 68,586 |
| R8 BMI 12--60 | 25 | 74 | 68,561 |

The final cleaned frame has 68,561 rows: 34,641 negative (50.53%) and 33,920
positive (49.47%). This is far from 50,000 rows.

Rows sharing all eleven predictor values were assigned as a group by a
seed-42, five-fold `StratifiedGroupKFold` split, taking one fold as test.
The raw partition is 55,999 train / 14,001 test; the cleaned subset is 54,820
train / 13,741 test. The saved `clean_v1` assignment has zero shared predictor
combinations between train and test. `raw_raw` trains and tests on raw rows. `clean_clean`
trains and tests only on rows surviving R1--R8. `clean_rawtest` trains on the
cleaned training subset but tests on every raw row in the same held-out
predictor groups as `clean_clean`, including removed rows in those groups.
Cleaning test rows therefore changes what the test set measures: B and C
answer different questions.

The table uses the earliest completed deterministic row for each logical
configuration and operating point in `results/heart_clean_v1.csv`. Values in
each cell are accuracy / precision / recall / F1 / specificity / ROC-AUC /
PR-AUC / Brier. Thresholds were selected only on a group-safe training-side
validation partition and then frozen.

| Configuration and frozen point | A raw_raw | B clean_clean | C clean_rawtest |
|---|---|---|---|
| Surrogate + RFE, max-F1 | 0.6964 / 0.6523 / 0.8401 / 0.7344 / 0.5529 / 0.7954 / 0.7808 / 0.1834 | 0.7064 / 0.6678 / 0.8107 / 0.7323 / 0.6039 / 0.7932 / 0.7780 / 0.1845 | 0.7075 / 0.6713 / 0.8126 / 0.7352 / 0.6026 / 0.7937 / 0.7790 / 0.1842 |
| Surrogate + RFE, recall >= 0.90 | 0.6513 / 0.5997 / 0.9089 / 0.7226 / 0.3940 / 0.7954 / 0.7808 / 0.1834 | 0.6564 / 0.6028 / 0.8990 / 0.7217 / 0.4182 / 0.7932 / 0.7780 / 0.1845 | 0.6586 / 0.6069 / 0.8994 / 0.7247 / 0.4181 / 0.7937 / 0.7790 / 0.1842 |
| XGBoost, max-F1 | 0.7157 / 0.6800 / 0.8143 / 0.7411 / 0.6173 / 0.8020 / 0.7911 / 0.1804 | 0.7163 / 0.6809 / 0.8044 / 0.7375 / 0.6297 / 0.8009 / 0.7898 / 0.1810 | 0.7174 / 0.6843 / 0.8066 / 0.7405 / 0.6284 / 0.8018 / 0.7927 / 0.1806 |
| XGBoost, recall >= 0.90 | 0.6612 / 0.6086 / 0.9017 / 0.7267 / 0.4210 / 0.8020 / 0.7911 / 0.1804 | 0.6644 / 0.6095 / 0.8979 / 0.7261 / 0.4349 / 0.8009 / 0.7898 / 0.1810 | 0.6667 / 0.6136 / 0.8989 / 0.7294 / 0.4347 / 0.8018 / 0.7927 / 0.1806 |
| PaRSEL + LDA, max-F1 | 0.5929 / 0.5542 / 0.9464 / 0.6991 / 0.2398 / 0.7764 / 0.7619 / 0.1920 | 0.6736 / 0.6230 / 0.8646 / 0.7242 / 0.4860 / 0.7800 / 0.7581 / 0.1912 | 0.6750 / 0.6268 / 0.8642 / 0.7266 / 0.4861 / 0.7799 / 0.7609 / 0.1912 |
| PaRSEL + LDA, recall >= 0.90 | 0.5583 / 0.5318 / 0.9714 / 0.6873 / 0.1458 / 0.7764 / 0.7619 / 0.1920 | 0.6010 / 0.5574 / 0.9462 / 0.7015 / 0.2620 / 0.7800 / 0.7581 / 0.1912 | 0.6037 / 0.5615 / 0.9443 / 0.7043 / 0.2637 / 0.7799 / 0.7609 / 0.1912 |
| PaRSEL + RFE, max-F1 | 0.6981 / 0.6566 / 0.8296 / 0.7331 / 0.5667 / 0.7910 / 0.7740 / 0.1853 | 0.7156 / 0.6813 / 0.8006 / 0.7361 / 0.6321 / 0.7947 / 0.7744 / 0.1835 | 0.7164 / 0.6846 / 0.8022 / 0.7387 / 0.6308 / 0.7951 / 0.7764 / 0.1833 |
| PaRSEL + RFE, recall >= 0.90 | 0.6497 / 0.5983 / 0.9104 / 0.7220 / 0.3894 / 0.7910 / 0.7740 / 0.1853 | 0.6475 / 0.5944 / 0.9088 / 0.7187 / 0.3908 / 0.7947 / 0.7744 / 0.1835 | 0.6497 / 0.5983 / 0.9094 / 0.7218 / 0.3903 / 0.7951 / 0.7764 / 0.1833 |

The evaluation launcher was interrupted while terminal sessions were being
monitored, which produced duplicate append-only submissions for several
identical run keys and repeated test scoring. Those duplicate rows are kept
for audit and are not used to choose any setting; they are a protocol failure
for the affected reruns. The primary rows above are the earliest completed
rows, and the duplicate-key anomaly is recorded in the ledger audit.

<!-- PAPER-PROTOCOL-REPLICATION:START -->

## Ledger evidence and protocol coverage

Coverage counts logical configurations, not raw rows or operating thresholds. The two protocol grids are separate. Duplicate configurations remain visible and prevent completion certification.

| Grid | Raw rows | Terminal cells | Expected | Missing | Duplicate configurations | Duplicate keys | Unexpected cells | Terminal coverage complete |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| legacy | 59 | 59 | 1152 | 1093 | 0 | 0 | 0 | no |
| audited_v2 | 59 | 59 | 1152 | 1093 | 0 | 0 | 0 | no |

### Prespecified PaRSEL + ROS + LDA comparisons

**paper protocol - not a valid generalisation estimate** applies to A. Gaps are A minus C on the same track and seed, never a comparison of test-selected maxima.

| Track | Seed | Status | Accuracy gap A−C | ROC-AUC gap A−C | Evidence |
|---|---:|---|---:|---:|---|
| diabetes | 42 | pending | — | — | missing matched A/C cells |
| diabetes | 0 | pending | — | — | missing matched A/C cells |
| diabetes | 1 | pending | — | — | missing matched A/C cells |
| diabetes | 2 | pending | — | — | missing matched A/C cells |
| heart | 42 | pending | — | — | missing matched A/C cells |

### Component evaluation ledger

Recorded rows: 12. Status counts: {'ok': 12}.
Duplicate component run keys: 0. No component is selected by test performance.

<!-- PAPER-PROTOCOL-REPLICATION:END -->

## Limitations

- The source contains 3,854 exact duplicate rows and repeated predictor combinations with conflicting labels. The primary variant retains all rows but groups identical predictors to prevent train/test contamination; deduplicated and predictor-grouped results remain separate.
- The positive class is approximately 8.5% of the primary test set. Accuracy can be misleading; PR-AUC, recall, precision, specificity, balanced accuracy, and confusion counts are reported alongside it.
- The primary Phase 1 baseline is a single seed-42 split and therefore does not measure between-seed variability. E1 adds repeated-seed CV for its listed model comparisons, but it does not turn every Phase 1 grid result into a multi-seed estimate.
- The group-safe primary split and 1.5-IQR train-fitted winsorization are leakage controls but are not specified by Noor et al.
- The LogitBoost-style additive logistic boosting model is a substitute, not canonical LogitBoost.
- Historical sampler-import failures remain in their original ledgers. Later labelled ProWRAS/LoRAS re-implementations and MWMOTE/RWOS package adapters were added; implementation availability does not establish a successful performance result for unrun cells.
- The paper's title/target mismatch, omission of the term “diabetes,” inconsistent recall values, and incompletely specified split and runtime protocol limit numerical comparability.
- The cardiovascular source has 70,000 rows compared with Table 12's approximate 50,000. The evaluated ProWRAS re-implementation skipped sampling under the near-balanced policy, so it supplies no evidence about the effect of active ProWRAS balancing. Source and implementation differences still prevent an exact Table 12 reproduction claim.
- The highest mean-F1 heart CV candidate, XGBoost + RFE (0.7243), exceeded the 600-second full-training fit limit. XGBoost + LDA also timed out during full training; XGBoost without reduction and PaRSEL + RFE timed out during validation fitting. The saved surrogate + RFE is the highest-CV candidate whose required fits completed within the limit, not the unconstrained top-ranked candidate.
- The validation-selected screening points trade specificity for recall. Diabetes screening specificity is 91.93%; heart screening specificity is 40.55%. In particular, the heart screening setting flags many negative cases, so its 89.98% test recall should not be presented without its confusion matrix and specificity.
- The dataset is observational and its source/population/labeling process may introduce subgroup and geographic biases. It is not a clinical dataset for diagnosis.

## Threats to Validity

- Duplicate rows and repeated predictor combinations can make a row-wise split
	optimistic; group-safe splitting is used as a control, but it differs from the
	paper's unspecified protocol.
- The test prevalence is about 8.5%, so accuracy and ROC-AUC can hide poor
	minority precision; PR-AUC and class-specific metrics are necessary.
- The paper's reducer ordering is ambiguous, and the project's train-only fit is
	intentionally more conservative. This can lower measured numbers while
	reducing leakage risk.
- The LogitBoost-style surrogate is not canonical LogitBoost, and unavailable
	specialized samplers cannot support configuration-matched claims.
- A single held-out split is not enough to establish general superiority;
	E1 intervals and paired tests improve stability evidence but do not replace
	an independent external evaluation.

## Future Work

Current evaluation status is generated below from ledger rows. E8 is a separate shared-feature model, not validation of the saved final diabetes model. No new evaluation is claimed without a row.

### Progress Snapshot

- **Completed:** leakage-aware diabetes data splits and baselines; Phase 1 priority experiments; E1 repeated-seed/statistical analysis; E2 threshold selection; E4 meta-learner comparison; E5 imbalance strategies; E6 calibration; E7 SHAP/subgroups; diabetes final model and demo; tracked-source heart/cardio audit, Table 12 grid, final model, model card, and two-track demo.
- **Still to do:** E3 additional base learners and drop-one ablations, and E8 independent Pima validation.
- **Paper-grid coverage:** partial. Failed and unavailable cells remain explicit; no percentage estimate is inferred from the prioritized subset.
- **Against the paper:** the main-data baseline falls short on accuracy, precision, and F1 while recall is close. RFE retained all eight diabetes predictors. The required FA verdict is **partially reproduced: SGD at 2 components only**. One-component LDA does not reproduce the reported strong result in this train-only pipeline. PaRSEL's boosted meta-learner is not consistently better than logistic regression, and paired tests show no significant error difference but higher surrogate ROC-AUC for the RFE comparisons. Configuration and split differences mean these are reproduction comparisons, not proof that the paper's implementation is wrong.

## References

1. A. Noor, N. Javaid, N. Alrajeh, B. Mansoor, A. Khaqan, and S. H. Bouk,
   “Heart Disease Prediction Using Stacking Model With Balancing Techniques
   and Dimensionality Reduction,” *IEEE Access*, vol. 11, 2023,
   doi: [10.1109/ACCESS.2023.3325681](https://doi.org/10.1109/ACCESS.2023.3325681).

<!-- GENERATED-PAPER-COMPARISON:START -->
## Generated paper Tables 3–12 and current evaluation status

Generated from `docs/generated/paper_comparison.json`; earlier report sections retain their frozen historical run scope. `ok` means a measured ledger row, not exact paper comparability or clinical validity. Missing cells read **not run**. Surrogate/true learners and reimplementations are explicit.

- E3 evaluation: recorded evidence: ok=2
- J8 training CV checkpoints: planned — not run
- J8 tuned evaluation: planned — not run
- E8 shared-feature evaluation: planned — not run

### E3 recorded component evaluations

Source: `generated/e3_components.csv`. These extensions add base learners to the fixed stack; they are separate from paper-table cells. No pending result is inferred.

| Track | Model / bases | Status | Accuracy | ROC-AUC | Run key |
|---|---|---|---:|---:|---|
| diabetes | PaRSEL / ["PAC", "Ridge", "SGD", "XGBoost", "LightGBM"] | ok | 0.9685515724213789 | 0.9728593583764307 | `COMPONENT:diabetes:f233fc470e904201f35310d061cb46ca0a6bc7ca5c3e428b769fb4f87f69929b:PaRSEL:ROS:none:LogitBoost_surrogate:PAC,Ridge,SGD,XGBoost,LightGBM:seed42:components_v1` |
| diabetes | PaRSEL / ["PAC", "Ridge", "SGD", "XGBoost", "CatBoost"] | ok | 0.9685015749212539 | 0.9733004785980838 | `COMPONENT:diabetes:f233fc470e904201f35310d061cb46ca0a6bc7ca5c3e428b769fb4f87f69929b:PaRSEL:ROS:none:LogitBoost_surrogate:PAC,Ridge,SGD,XGBoost,CatBoost:seed42:components_v1` |

### Published Table 3: current component comparison

Values: accuracy / F1 / precision / recall. Our F1 is binary; the paper's averaging conventions are not fully specified. Paper times are raw printed strings; our fit timers and hardware differ.

| Model | Reducer | Variant | Seed | Paper (%) | Ours (%) | Paper time | Our seconds | Status | Run key | Note |
|---|---|---|---:|---|---|---|---|---|---|---|
| PAC | none | grouped_components | 42 | 83% / 86% / 30% / 83% | not run | 44 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ; re-implementation, not reference code |
| Ridge | none | grouped_components | 42 | 87% / 89% / 38% / 82% | not run | 33 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ; re-implementation, not reference code |
| SGD | none | grouped_components | 42 | 92% / 93% / 93% / 92% | not run | 55 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ; re-implementation, not reference code |
| XGBoost | none | grouped_components | 42 | 92% / 92% / 52% / 81% | not run | 32 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ; re-implementation, not reference code |
| LogitBoost | none | grouped_components | 42 | 92% / 92% / 52% / 82% | not run | 51 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ; re-implementation, not reference code |
| PaRSEL | none | grouped_components | 42 | 97% / 80% / 93% / 70% | not run | 1 min 3 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ; re-implementation, not reference code; our primary comparison uses labelled surrogate meta-learner |
| PaRSEL | none | grouped_true_meta | 42 | 97% / 80% / 93% / 70% | not run | 1 min 3 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ; re-implementation, not reference code; our primary comparison uses true LogitBoost meta-learner |
| PAC | RFE | grouped_components | 42 | 89% / 90% / 43% / 90% | not run | 57 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ; re-implementation, not reference code |
| Ridge | RFE | grouped_components | 42 | 87% / 89% / 39% / 82% | not run | 14 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ; re-implementation, not reference code |
| SGD | RFE | grouped_components | 42 | 88% / 89% / 93% / 88% | not run | 7 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ; re-implementation, not reference code |
| XGBoost | RFE | grouped_components | 42 | 92% / 93% / 54% / 81% | not run | 12 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ; re-implementation, not reference code |
| LogitBoost | RFE | grouped_components | 42 | 92% / 93% / 53% / 82% | not run | 20 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ; re-implementation, not reference code |
| PaRSEL | RFE | grouped_components | 42 | 97% / 80% / 93% / 70% | not run | 1 min 9 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ; re-implementation, not reference code; our primary comparison uses labelled surrogate meta-learner |
| PaRSEL | RFE | grouped_true_meta | 42 | 97% / 80% / 93% / 70% | not run | 1 min 9 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ; re-implementation, not reference code; our primary comparison uses true LogitBoost meta-learner |
| PAC | LDA | grouped_components | 42 | 81% / 84% / 30% / 81% | not run | 36 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ; re-implementation, not reference code |
| Ridge | LDA | grouped_components | 42 | 87% / 89% / 38% / 82% | not run | 16 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ; re-implementation, not reference code |
| SGD | LDA | grouped_components | 42 | 88% / 89% / 93% / 88% | not run | 22 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ; re-implementation, not reference code |
| XGBoost | LDA | grouped_components | 42 | 88% / 89% / 40% / 80% | 88.0256% / 54.6144% / 40.2852% / 84.7647% | 8 sec | 19.121407493999868 | ok | COMPONENT:diabetes:f233fc470e904201f35310d061cb46ca0a6bc7ca5c3e428b769fb4f87f69929b:XGBoost:ProWRAS_reimplementation:LDA:LogitBoost_surrogate:PAC,Ridge,SGD,XGBoost:seed42:components_v1 | similar configuration, not exact replication; split/parameters may differ; re-implementation, not reference code |
| LogitBoost | LDA | grouped_components | 42 | 87% / 89% / 39% / 81% | not run | 14 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ; re-implementation, not reference code |
| PaRSEL | LDA | grouped_components | 42 | 97% / 80% / 96% / 68% | 46.9427% / 19.5573% / 11.2252% / 75.8824% | 1 min 7 sec | 112.75524400300014 | ok | COMPONENT:diabetes:f233fc470e904201f35310d061cb46ca0a6bc7ca5c3e428b769fb4f87f69929b:PaRSEL:ProWRAS_reimplementation:LDA:LogitBoost_surrogate:PAC,Ridge,SGD,XGBoost:seed42:components_v1 | similar configuration, not exact replication; split/parameters may differ; re-implementation, not reference code; our primary comparison uses labelled surrogate meta-learner |
| PaRSEL | LDA | grouped_true_meta | 42 | 97% / 80% / 96% / 68% | 95.2852% / 67.9361% / 80.4996% / 58.7647% | 1 min 7 sec | 58.736795855999844 | ok | COMPONENT:diabetes:f233fc470e904201f35310d061cb46ca0a6bc7ca5c3e428b769fb4f87f69929b:PaRSEL:ProWRAS_reimplementation:LDA:LogitBoost_true:PAC,Ridge,SGD,XGBoost:seed42:components_v1 | similar configuration, not exact replication; split/parameters may differ; re-implementation, not reference code; our primary comparison uses true LogitBoost meta-learner |
| PAC | FA | grouped_components | 42 | 75% / 74% / 69% / 75% | not run | 13 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ; re-implementation, not reference code |
| Ridge | FA | grouped_components | 42 | 76% / 76% / 71% / 87% | not run | 9 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ; re-implementation, not reference code |
| SGD | FA | grouped_components | 42 | 76% / 76% / 77% / 76% | not run | 16 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ; re-implementation, not reference code |
| XGBoost | FA | grouped_components | 42 | 80% / 80% / 77% / 87% | not run | 17 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ; re-implementation, not reference code |
| LogitBoost | FA | grouped_components | 42 | 82% / 82% / 79% / 87% | not run | 11 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ; re-implementation, not reference code |
| PaRSEL | FA | grouped_components | 42 | 82% / 83% / 79% / 87% | not run | 1 min 3 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ; re-implementation, not reference code; our primary comparison uses labelled surrogate meta-learner |
| PaRSEL | FA | grouped_true_meta | 42 | 82% / 83% / 79% / 87% | not run | 1 min 3 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ; re-implementation, not reference code; our primary comparison uses true LogitBoost meta-learner |

Historical and matched paper-protocol variants: [generated Table 3](generated/paper_table_03.md).

### Published Table 4: current component comparison

Values: accuracy / F1 / precision / recall. Our F1 is binary; the paper's averaging conventions are not fully specified. Paper times are raw printed strings; our fit timers and hardware differ.

| Model | Reducer | Variant | Seed | Paper (%) | Ours (%) | Paper time | Our seconds | Status | Run key | Note |
|---|---|---|---:|---|---|---|---|---|---|---|
| PAC | LDA | training_CV_selected | 42 | 91% / 90% / 91% / 90% | not run | 15 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ; re-implementation, not reference code; only selected candidate is test-scored |
| Ridge | LDA | training_CV_selected | 42 | 91% / 90% / 87% / 95% | not run | 12 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ; re-implementation, not reference code; only selected candidate is test-scored |
| SGD | LDA | training_CV_selected | 42 | 91% / 91% / 91% / 91% | not run | 10 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ; re-implementation, not reference code; only selected candidate is test-scored |
| XGBoost | LDA | training_CV_selected | 42 | 91% / 90% / 92% / 59% | not run | 15 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ; re-implementation, not reference code; only selected candidate is test-scored |
| LogitBoost | LDA | training_CV_selected | 42 | 91% / 91% / 90% / 92% | not run | 14 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ; re-implementation, not reference code; only selected candidate is test-scored |
| PaRSEL | LDA | training_CV_selected | 42 | 98% / 95% / 94% / 97% | not run | 10 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ; re-implementation, not reference code; our primary comparison uses labelled surrogate meta-learner; only selected candidate is test-scored |

Historical and matched paper-protocol variants: [generated Table 4](generated/paper_table_04.md).

### Published Table 5: current component comparison

Values: accuracy / F1 / precision / recall. Our F1 is binary; the paper's averaging conventions are not fully specified. Paper times are raw printed strings; our fit timers and hardware differ.

| Model | Reducer | Variant | Seed | Paper (%) | Ours (%) | Paper time | Our seconds | Status | Run key | Note |
|---|---|---|---:|---|---|---|---|---|---|---|
| PAC | none | grouped_components | 42 | 70% / 76% / 10% / 70% | not run | 41 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ; re-implementation, not reference code |
| Ridge | none | grouped_components | 42 | 76% / 80% / 30% / 78% | not run | 39 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ; re-implementation, not reference code |
| SGD | none | grouped_components | 42 | 68% / 70% / 45% / 62% | not run | 45sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ; re-implementation, not reference code |
| XGBoost | none | grouped_components | 42 | 83% / 83% / 52% / 81% | not run | 31 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ; re-implementation, not reference code |
| LogitBoost | none | grouped_components | 42 | 83% / 82% / 52% / 82% | not run | 55 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ; re-implementation, not reference code |
| PaRSEL | none | grouped_components | 42 | 97% / 80% / 97% / 68% | not run | 1 min 40 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ; re-implementation, not reference code; our primary comparison uses labelled surrogate meta-learner |
| PaRSEL | none | grouped_true_meta | 42 | 97% / 80% / 97% / 68% | not run | 1 min 40 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ; re-implementation, not reference code; our primary comparison uses true LogitBoost meta-learner |
| PAC | RFE | grouped_components | 42 | 69% / 75% / 18% / 69% | not run | 19 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ; re-implementation, not reference code |
| Ridge | RFE | grouped_components | 42 | 85% / 87% / 34% / 75% | not run | 10 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ; re-implementation, not reference code |
| SGD | RFE | grouped_components | 42 | 90% / 91% / 93% / 90% | not run | 17sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ; re-implementation, not reference code |
| XGBoost | RFE | grouped_components | 42 | 94% / 94% / 67% / 73% | not run | 13 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ; re-implementation, not reference code |
| LogitBoost | RFE | grouped_components | 42 | 95% / 94% / 69% / 73% | not run | 24 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ; re-implementation, not reference code |
| PaRSEL | RFE | grouped_components | 42 | 97% / 80% / 99% / 67% | not run | 1 min 7 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ; re-implementation, not reference code; our primary comparison uses labelled surrogate meta-learner |
| PaRSEL | RFE | grouped_true_meta | 42 | 97% / 80% / 99% / 67% | not run | 1 min 7 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ; re-implementation, not reference code; our primary comparison uses true LogitBoost meta-learner |
| PAC | LDA | grouped_components | 42 | 94% / 93% / 75% / 94% | not run | 19 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ; re-implementation, not reference code |
| Ridge | LDA | grouped_components | 42 | 87% / 89% / 38% / 81% | not run | 24 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ; re-implementation, not reference code |
| SGD | LDA | grouped_components | 42 | 90% / 91% / 93% / 90% | not run | 14sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ; re-implementation, not reference code |
| XGBoost | LDA | grouped_components | 42 | 92% / 90% / 99% / 18% | 86.6657% / 52.3154% / 37.5803% / 86.0588% | 13 sec | 22.411707494999973 | ok | COMPONENT:diabetes:f233fc470e904201f35310d061cb46ca0a6bc7ca5c3e428b769fb4f87f69929b:XGBoost:LoRAS_reimplementation:LDA:LogitBoost_surrogate:PAC,Ridge,SGD,XGBoost:seed42:components_v1 | similar configuration, not exact replication; split/parameters may differ; re-implementation, not reference code |
| LogitBoost | LDA | grouped_components | 42 | 92% / 90% / 99% / 17% | not run | 16 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ; re-implementation, not reference code |
| PaRSEL | LDA | grouped_components | 42 | 97% / 81% / 99% / 65% | 74.1413% / 28.0467% / 18.3673% / 59.2941% | 1 min 8 sec | 118.61307877099989 | ok | COMPONENT:diabetes:f233fc470e904201f35310d061cb46ca0a6bc7ca5c3e428b769fb4f87f69929b:PaRSEL:LoRAS_reimplementation:LDA:LogitBoost_surrogate:PAC,Ridge,SGD,XGBoost:seed42:components_v1 | similar configuration, not exact replication; split/parameters may differ; re-implementation, not reference code; our primary comparison uses labelled surrogate meta-learner |
| PaRSEL | LDA | grouped_true_meta | 42 | 97% / 81% / 99% / 65% | not run | 1 min 8 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ; re-implementation, not reference code; our primary comparison uses true LogitBoost meta-learner |
| PAC | FA | grouped_components | 42 | 49% / 33% / 10% / 50% | not run | 15 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ; re-implementation, not reference code |
| Ridge | FA | grouped_components | 42 | 49% / 33% / 9% / 45% | not run | 45 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ; re-implementation, not reference code |
| SGD | FA | grouped_components | 42 | 49% / 33% / 25% / 50% | not run | 50 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ; re-implementation, not reference code |
| XGBoost | FA | grouped_components | 42 | 50% / 33% / 15% / 41% | not run | 15 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ; re-implementation, not reference code |
| LogitBoost | FA | grouped_components | 42 | 50% / 35% / 25% / 31% | not run | 30 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ; re-implementation, not reference code |
| PaRSEL | FA | grouped_components | 42 | 50% / 31% / 20% / 35% | not run | 10 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ; re-implementation, not reference code; our primary comparison uses labelled surrogate meta-learner |
| PaRSEL | FA | grouped_true_meta | 42 | 50% / 31% / 20% / 35% | not run | 10 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ; re-implementation, not reference code; our primary comparison uses true LogitBoost meta-learner |

Historical and matched paper-protocol variants: [generated Table 5](generated/paper_table_05.md).

### Published Table 6: current component comparison

Values: accuracy / F1 / precision / recall. Our F1 is binary; the paper's averaging conventions are not fully specified. Paper times are raw printed strings; our fit timers and hardware differ.

| Model | Reducer | Variant | Seed | Paper (%) | Ours (%) | Paper time | Our seconds | Status | Run key | Note |
|---|---|---|---:|---|---|---|---|---|---|---|
| PAC | none | grouped_components | 42 | 89% / 90% / 41% / 89% | not run | 49 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| Ridge | none | grouped_components | 42 | 87% / 89% / 39% / 86% | not run | 53 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| SGD | none | grouped_components | 42 | 86% / 88% / 93% / 86% | not run | 32 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| XGBoost | none | grouped_components | 42 | 92% / 93% / 52% / 88% | not run | 1 min | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| LogitBoost | none | grouped_components | 42 | 91% / 92% / 50% / 90% | not run | 37 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| PaRSEL | none | grouped_components | 42 | 97% / 80% / 99% / 67% | not run | 1 min 19 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ; our primary comparison uses labelled surrogate meta-learner |
| PaRSEL | none | grouped_true_meta | 42 | 97% / 80% / 99% / 67% | not run | 1 min 19 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ; our primary comparison uses true LogitBoost meta-learner |
| PAC | RFE | grouped_components | 42 | 49% / 90% / 59% / 13% | not run | 49 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| Ridge | RFE | grouped_components | 42 | 87% / 89% / 39% / 87% | not run | 10 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| SGD | RFE | grouped_components | 42 | 76% / 81% / 93% / 76% | not run | 25 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| XGBoost | RFE | grouped_components | 42 | 92% / 93% / 52% / 88% | not run | 28 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| LogitBoost | RFE | grouped_components | 42 | 91% / 92% / 50% / 90% | not run | 21 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| PaRSEL | RFE | grouped_components | 42 | 97% / 80% / 99% / 67% | not run | 1 min 3 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ; our primary comparison uses labelled surrogate meta-learner |
| PaRSEL | RFE | grouped_true_meta | 42 | 97% / 80% / 99% / 67% | not run | 1 min 3 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ; our primary comparison uses true LogitBoost meta-learner |
| PAC | LDA | grouped_components | 42 | 79% / 84% / 28% / 79% | not run | 12 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| Ridge | LDA | grouped_components | 42 | 87% / 89% / 38% / 81% | not run | 26 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| SGD | LDA | grouped_components | 42 | 87% / 89% / 93% / 87% | not run | 23 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| XGBoost | LDA | grouped_components | 42 | 87% / 90% / 39% / 80% | not run | 6 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| LogitBoost | LDA | grouped_components | 42 | 88% / 89% / 40% / 81% | not run | 18 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| PaRSEL | LDA | grouped_components | 42 | 97% / 81% / 99% / 64% | not run | 1 min 4 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ; our primary comparison uses labelled surrogate meta-learner |
| PaRSEL | LDA | grouped_true_meta | 42 | 97% / 81% / 99% / 64% | not run | 1 min 4 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ; our primary comparison uses true LogitBoost meta-learner |
| PAC | FA | grouped_components | 42 | 49% / 31% / 0% / 50% | not run | 8 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| Ridge | FA | grouped_components | 42 | 49% / 31% / 0% / 0% | not run | 9 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| SGD | FA | grouped_components | 42 | 50% / 33% / 25% / 50% | not run | 14 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| XGBoost | FA | grouped_components | 42 | 49% / 33% / 0% / 0% | not run | 14 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| LogitBoost | FA | grouped_components | 42 | 49% / 33% / 0% / 0% | not run | 9 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| PaRSEL | FA | grouped_components | 42 | 50% / 0% / 0% / 0% | not run | 13 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ; our primary comparison uses labelled surrogate meta-learner |
| PaRSEL | FA | grouped_true_meta | 42 | 50% / 0% / 0% / 0% | not run | 13 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ; our primary comparison uses true LogitBoost meta-learner |

Historical and matched paper-protocol variants: [generated Table 6](generated/paper_table_06.md).

### Published Table 7: current component comparison

Values: accuracy / F1 / precision / recall. Our F1 is binary; the paper's averaging conventions are not fully specified. Paper times are raw printed strings; our fit timers and hardware differ.

| Model | Reducer | Variant | Seed | Paper (%) | Ours (%) | Paper time | Our seconds | Status | Run key | Note |
|---|---|---|---:|---|---|---|---|---|---|---|
| PAC | none | grouped_components | 42 | 83% / 86% / 31% / 83% | not run | 59 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| Ridge | none | grouped_components | 42 | 82% / 85% / 30% / 88% | not run | 43 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| SGD | none | grouped_components | 42 | 65% / 73% / 92% / 65% | not run | 41 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| XGBoost | none | grouped_components | 42 | 88% / 90% / 43% / 88% | not run | 1 min 4 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| LogitBoost | none | grouped_components | 42 | 88% / 90% / 41% / 89% | not run | 56 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| PaRSEL | none | grouped_components | 42 | 97% / 80% / 98% / 67% | not run | 1 min 18 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ; our primary comparison uses labelled surrogate meta-learner |
| PaRSEL | none | grouped_true_meta | 42 | 97% / 80% / 98% / 67% | not run | 1 min 18 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ; our primary comparison uses true LogitBoost meta-learner |
| PAC | RFE | grouped_components | 42 | 83% / 86% / 31% / 83% | not run | 39 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| Ridge | RFE | grouped_components | 42 | 81% / 85% / 30% / 88% | not run | 10 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| SGD | RFE | grouped_components | 42 | 92% / 92% / 93% / 92% | not run | 56 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| XGBoost | RFE | grouped_components | 42 | 88% / 90% / 43% / 88% | not run | 56 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| LogitBoost | RFE | grouped_components | 42 | 88% / 90% / 41% / 90% | not run | 52 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| PaRSEL | RFE | grouped_components | 42 | 96% / 78% / 78% / 77% | not run | 1 min 8 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ; our primary comparison uses labelled surrogate meta-learner |
| PaRSEL | RFE | grouped_true_meta | 42 | 96% / 78% / 78% / 77% | not run | 1 min 8 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ; our primary comparison uses true LogitBoost meta-learner |
| PAC | LDA | grouped_components | 42 | 84% / 86% / 33% / 84% | not run | 7 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| Ridge | LDA | grouped_components | 42 | 87% / 89% / 39% / 81% | not run | 5 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| SGD | LDA | grouped_components | 42 | 88% / 90% / 93% / 88% | not run | 14 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| XGBoost | LDA | grouped_components | 42 | 92% / 90% / 99% / 18% | not run | 13 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| LogitBoost | LDA | grouped_components | 42 | 92% / 91% / 99% / 17% | not run | 9 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| PaRSEL | LDA | grouped_components | 42 | 97% / 80% / 98% / 66% | not run | 1 min 5 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ; our primary comparison uses labelled surrogate meta-learner |
| PaRSEL | LDA | grouped_true_meta | 42 | 97% / 80% / 98% / 66% | not run | 1 min 5 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ; our primary comparison uses true LogitBoost meta-learner |
| PAC | FA | grouped_components | 42 | 50% / 34% / 0% / 50% | not run | 14 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| Ridge | FA | grouped_components | 42 | 50% / 33% / 0% / 0% | not run | 24 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| SGD | FA | grouped_components | 42 | 50% / 33% / 25% / 50% | not run | 14 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| XGBoost | FA | grouped_components | 42 | 49% / 33% / 0% / 0% | not run | 15 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| LogitBoost | FA | grouped_components | 42 | 49% / 33% / 0% / 0% | not run | 60 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| PaRSEL | FA | grouped_components | 42 | 50% / 10% / 0% / 0% | not run | 19 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ; our primary comparison uses labelled surrogate meta-learner |
| PaRSEL | FA | grouped_true_meta | 42 | 50% / 10% / 0% / 0% | not run | 19 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ; our primary comparison uses true LogitBoost meta-learner |

Historical and matched paper-protocol variants: [generated Table 7](generated/paper_table_07.md).

### Published Table 8: current component comparison

Values: accuracy / F1 / precision / recall. Our F1 is binary; the paper's averaging conventions are not fully specified. Paper times are raw printed strings; our fit timers and hardware differ.

| Model | Reducer | Variant | Seed | Paper (%) | Ours (%) | Paper time | Our seconds | Status | Run key | Note |
|---|---|---|---:|---|---|---|---|---|---|---|
| PAC | none | grouped_components | 42 | 69% / 76% / 20% / 69% | not run | 39 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| Ridge | none | grouped_components | 42 | 85% / 87% / 35% / 85% | not run | 41 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| SGD | none | grouped_components | 42 | 65% / 73% / 92% / 65% | not run | 1 min | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| XGBoost | none | grouped_components | 42 | 91% / 92% / 49% / 84% | not run | 55 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| LogitBoost | none | grouped_components | 42 | 90% / 91% / 47% / 86% | not run | 34 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| PaRSEL | none | grouped_components | 42 | 97% / 80% / 99% / 67% | not run | 2 min 12 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ; our primary comparison uses labelled surrogate meta-learner |
| PaRSEL | none | grouped_true_meta | 42 | 97% / 80% / 99% / 67% | not run | 2 min 12 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ; our primary comparison uses true LogitBoost meta-learner |
| PAC | RFE | grouped_components | 42 | 81% / 85% / 30% / 81% | not run | 41 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| Ridge | RFE | grouped_components | 42 | 85% / 87% / 35% / 85% | not run | 15 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| SGD | RFE | grouped_components | 42 | 91% / 92% / 93% / 91% | not run | 7 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| XGBoost | RFE | grouped_components | 42 | 91% / 92% / 50% / 85% | not run | 12 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| LogitBoost | RFE | grouped_components | 42 | 90% / 91% / 47% / 86% | not run | 21 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| PaRSEL | RFE | grouped_components | 42 | 97% / 81% / 99% / 64% | not run | 1 min 2 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ; our primary comparison uses labelled surrogate meta-learner |
| PaRSEL | RFE | grouped_true_meta | 42 | 97% / 81% / 99% / 64% | not run | 1 min 2 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ; our primary comparison uses true LogitBoost meta-learner |
| PAC | LDA | grouped_components | 42 | 94% / 93% / 79% / 94% | not run | 14 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| Ridge | LDA | grouped_components | 42 | 94% / 92% / 78% / 49% | not run | 29 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| SGD | LDA | grouped_components | 42 | 94% / 94% / 94% / 95% | not run | 18 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| XGBoost | LDA | grouped_components | 42 | 94% / 93% / 75% / 47% | not run | 6 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| LogitBoost | LDA | grouped_components | 42 | 94% / 93% / 75% / 51% | not run | 21 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| PaRSEL | LDA | grouped_components | 42 | 97% / 81% / 99% / 65% | not run | 1 min 5 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ; our primary comparison uses labelled surrogate meta-learner |
| PaRSEL | LDA | grouped_true_meta | 42 | 97% / 81% / 99% / 65% | not run | 1 min 5 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ; our primary comparison uses true LogitBoost meta-learner |
| PAC | FA | grouped_components | 42 | 48% / 32% / 0% / 50% | not run | 6 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| Ridge | FA | grouped_components | 42 | 49% / 33% / 0% / 0% | not run | 14 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| SGD | FA | grouped_components | 42 | 50% / 33% / 25% / 50% | not run | 17 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| XGBoost | FA | grouped_components | 42 | 48% / 31% / 0% / 0% | not run | 43 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| LogitBoost | FA | grouped_components | 42 | 49% / 33% / 0% / 0% | not run | 6 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| PaRSEL | FA | grouped_components | 42 | 50% / 0% / 0% / 0% | not run | 12 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ; our primary comparison uses labelled surrogate meta-learner |
| PaRSEL | FA | grouped_true_meta | 42 | 50% / 0% / 0% / 0% | not run | 12 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ; our primary comparison uses true LogitBoost meta-learner |

Historical and matched paper-protocol variants: [generated Table 8](generated/paper_table_08.md).

### Published Table 9: current component comparison

Values: accuracy / F1 / precision / recall. Our F1 is binary; the paper's averaging conventions are not fully specified. Paper times are raw printed strings; our fit timers and hardware differ.

| Model | Reducer | Variant | Seed | Paper (%) | Ours (%) | Paper time | Our seconds | Status | Run key | Note |
|---|---|---|---:|---|---|---|---|---|---|---|
| PAC | none | grouped_components | 42 | 87% / 89% / 37% / 87% | not run | 1 min | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| Ridge | none | grouped_components | 42 | 83% / 86% / 33% / 87% | not run | 56 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| SGD | none | grouped_components | 42 | 74% / 80% / 92% / 74% | not run | 49 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| XGBoost | none | grouped_components | 42 | 91% / 92% / 50% / 85% | not run | 1 min 5 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| LogitBoost | none | grouped_components | 42 | 90% / 91% / 47% / 83% | not run | 1 min | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| PaRSEL | none | grouped_components | 42 | 97% / 80% / 99% / 68% | not run | 1 min 45 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ; our primary comparison uses labelled surrogate meta-learner |
| PaRSEL | none | grouped_true_meta | 42 | 97% / 80% / 99% / 68% | not run | 1 min 45 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ; our primary comparison uses true LogitBoost meta-learner |
| PAC | RFE | grouped_components | 42 | 87% / 88% / 38% / 87% | not run | 27 min | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| Ridge | RFE | grouped_components | 42 | 83% / 86% / 33% / 87% | not run | 5 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| SGD | RFE | grouped_components | 42 | 81% / 85% / 93% / 81% | not run | 17 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| XGBoost | RFE | grouped_components | 42 | 91% / 92% / 49% / 85% | not run | 12 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| LogitBoost | RFE | grouped_components | 42 | 90% / 91% / 47% / 87% | not run | 22 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| PaRSEL | RFE | grouped_components | 42 | 97% / 80% / 98% / 67% | not run | 1 min 15 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ; our primary comparison uses labelled surrogate meta-learner |
| PaRSEL | RFE | grouped_true_meta | 42 | 97% / 80% / 98% / 67% | not run | 1 min 15 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ; our primary comparison uses true LogitBoost meta-learner |
| PAC | LDA | grouped_components | 42 | 94% / 94% / 72% / 94% | not run | 22 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| Ridge | LDA | grouped_components | 42 | 94% / 93% / 78% / 49% | not run | 30 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| SGD | LDA | grouped_components | 42 | 93% / 94% / 93% / 94% | not run | 15sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| XGBoost | LDA | grouped_components | 42 | 91% / 87% / 94% / 40% | not run | 6 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| LogitBoost | LDA | grouped_components | 42 | 94% / 93% / 80% / 46% | not run | 15 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| PaRSEL | LDA | grouped_components | 42 | 97% / 80% / 98% / 65% | not run | 1 min 7 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ; our primary comparison uses labelled surrogate meta-learner |
| PaRSEL | LDA | grouped_true_meta | 42 | 97% / 80% / 98% / 65% | not run | 1 min 7 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ; our primary comparison uses true LogitBoost meta-learner |
| PAC | FA | grouped_components | 42 | 47% / 31% / 0% / 50% | not run | 5 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| Ridge | FA | grouped_components | 42 | 48% / 33% / 0% / 0% | not run | 6 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| SGD | FA | grouped_components | 42 | 49% / 33% / 25% / 50% | not run | 14 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| XGBoost | FA | grouped_components | 42 | 49% / 33% / 0% / 0% | not run | 15 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| LogitBoost | FA | grouped_components | 42 | 50% / 34% / 0% / 0% | not run | 3 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| PaRSEL | FA | grouped_components | 42 | 50% / 0% / 0% / 0% | not run | 13 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ; our primary comparison uses labelled surrogate meta-learner |
| PaRSEL | FA | grouped_true_meta | 42 | 50% / 0% / 0% / 0% | not run | 13 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ; our primary comparison uses true LogitBoost meta-learner |

Historical and matched paper-protocol variants: [generated Table 9](generated/paper_table_09.md).

### Published Table 10: current component comparison

Values: accuracy / F1 / precision / recall. Our F1 is binary; the paper's averaging conventions are not fully specified. Paper times are raw printed strings; our fit timers and hardware differ.

| Model | Reducer | Variant | Seed | Paper (%) | Ours (%) | Paper time | Our seconds | Status | Run key | Note |
|---|---|---|---:|---|---|---|---|---|---|---|
| PAC | none | grouped_components | 42 | 90% / 91% / 45% / 90% | not run | 53 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| Ridge | none | grouped_components | 42 | 87% / 89% / 39% / 86% | not run | 39 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| SGD | none | grouped_components | 42 | 82% / 85% / 93% / 82% | not run | 59 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| XGBoost | none | grouped_components | 42 | 97% / 96% / 96% / 69% | not run | 1 min 2 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| LogitBoost | none | grouped_components | 42 | 97% / 97% / 97% / 69% | not run | 49 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| PaRSEL | none | grouped_components | 42 | 97% / 80% / 95% / 65% | not run | 1 min 43 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ; our primary comparison uses labelled surrogate meta-learner |
| PaRSEL | none | grouped_true_meta | 42 | 97% / 80% / 95% / 65% | not run | 1 min 43 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ; our primary comparison uses true LogitBoost meta-learner |
| PAC | RFE | grouped_components | 42 | 85% / 87% / 35% / 85% | not run | 20 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| Ridge | RFE | grouped_components | 42 | 87% / 89% / 39% / 86% | not run | 6 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| SGD | RFE | grouped_components | 42 | 94% / 93% / 93% / 94% | not run | 7 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| XGBoost | RFE | grouped_components | 42 | 97% / 96% / 95% / 69% | not run | 17 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| LogitBoost | RFE | grouped_components | 42 | 97% / 97% / 97% / 70% | not run | 8 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| PaRSEL | RFE | grouped_components | 42 | 97% / 81% / 98% / 64% | not run | 1 min 18 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ; our primary comparison uses labelled surrogate meta-learner |
| PaRSEL | RFE | grouped_true_meta | 42 | 97% / 81% / 98% / 64% | not run | 1 min 18 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ; our primary comparison uses true LogitBoost meta-learner |
| PAC | LDA | grouped_components | 42 | 93% / 92% / 95% / 93% | not run | 9 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| Ridge | LDA | grouped_components | 42 | 92% / 91% / 99% / 18% | not run | 18 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| SGD | LDA | grouped_components | 42 | 92% / 90% / 93% / 92% | not run | 13 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| XGBoost | LDA | grouped_components | 42 | 92% / 91% / 99% / 18% | not run | 8 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| LogitBoost | LDA | grouped_components | 42 | 93% / 90% / 99% / 18% | not run | 4 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| PaRSEL | LDA | grouped_components | 42 | 97% / 80% / 93% / 67% | not run | 1 min 6 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ; our primary comparison uses labelled surrogate meta-learner |
| PaRSEL | LDA | grouped_true_meta | 42 | 97% / 80% / 93% / 67% | not run | 1 min 6 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ; our primary comparison uses true LogitBoost meta-learner |
| PAC | FA | grouped_components | 42 | 48% / 33% / 0% / 50% | not run | 12 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| Ridge | FA | grouped_components | 42 | 45% / 31% / 0% / 0% | not run | 5 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| SGD | FA | grouped_components | 42 | 50% / 35% / 25% / 50% | not run | 24 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| XGBoost | FA | grouped_components | 42 | 50% / 34% / 0% / 0% | not run | 15 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| LogitBoost | FA | grouped_components | 42 | 49% / 33% / 0% / 0% | not run | 35 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| PaRSEL | FA | grouped_components | 42 | 50% / 0% / 0% / 0% | not run | 10 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ; our primary comparison uses labelled surrogate meta-learner |
| PaRSEL | FA | grouped_true_meta | 42 | 50% / 0% / 0% / 0% | not run | 10 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ; our primary comparison uses true LogitBoost meta-learner |

Historical and matched paper-protocol variants: [generated Table 10](generated/paper_table_10.md).

### Published Table 11: current component comparison

Values: accuracy / F1 / precision / recall. Our F1 is binary; the paper's averaging conventions are not fully specified. Paper times are raw printed strings; our fit timers and hardware differ.

| Model | Reducer | Variant | Seed | Paper (%) | Ours (%) | Paper time | Our seconds | Status | Run key | Note |
|---|---|---|---:|---|---|---|---|---|---|---|
| PAC | none | grouped_components | 42 | 82% / 86% / 31% / 82% | not run | 43 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| Ridge | none | grouped_components | 42 | 87% / 89% / 39% / 86% | not run | 54 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| SGD | none | grouped_components | 42 | 78% / 83% / 93% / 78% | not run | 1 min 2 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| XGBoost | none | grouped_components | 42 | 92% / 93% / 52% / 88% | not run | 55 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| LogitBoost | none | grouped_components | 42 | 91% / 92% / 50% / 90% | not run | 49 se3c | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| PaRSEL | none | grouped_components | 42 | 97% / 80% / 98% / 67% | not run | 1 min 19 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ; our primary comparison uses labelled surrogate meta-learner |
| PaRSEL | none | grouped_true_meta | 42 | 97% / 80% / 98% / 67% | not run | 1 min 19 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ; our primary comparison uses true LogitBoost meta-learner |
| PAC | RFE | grouped_components | 42 | 85% / 87% / 35% / 85% | not run | 20 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| Ridge | RFE | grouped_components | 42 | 87% / 89% / 39% / 86% | not run | 6 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| SGD | RFE | grouped_components | 42 | 94% / 93% / 93% / 94% | not run | 7 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| XGBoost | RFE | grouped_components | 42 | 97% / 96% / 95% / 69% | not run | 17 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| LogitBoost | RFE | grouped_components | 42 | 97% / 97% / 97% / 70% | not run | 8 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| PaRSEL | RFE | grouped_components | 42 | 97% / 81% / 98% / 64% | not run | 1 min 18 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ; our primary comparison uses labelled surrogate meta-learner |
| PaRSEL | RFE | grouped_true_meta | 42 | 97% / 81% / 98% / 64% | not run | 1 min 18 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ; our primary comparison uses true LogitBoost meta-learner |
| PAC | LDA | grouped_components | 42 | 93% / 91% / 97% / 93% | not run | 9 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| Ridge | LDA | grouped_components | 42 | 92% / 91% / 99% / 18% | not run | 37 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| SGD | LDA | grouped_components | 42 | 92% / 90% / 97% / 92% | not run | 23 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| XGBoost | LDA | grouped_components | 42 | 92% / 90% / 99% / 18% | not run | 5 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| LogitBoost | LDA | grouped_components | 42 | 92% / 90% / 99% / 17% | not run | 18 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| PaRSEL | LDA | grouped_components | 42 | 97% / 81% / 99% / 67% | not run | 1 min 7 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ; our primary comparison uses labelled surrogate meta-learner |
| PaRSEL | LDA | grouped_true_meta | 42 | 97% / 81% / 99% / 67% | not run | 1 min 7 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ; our primary comparison uses true LogitBoost meta-learner |
| PAC | FA | grouped_components | 42 | 48% / 33% / 0% / 50% | not run | 12 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| Ridge | FA | grouped_components | 42 | 45% / 31% / 0% / 0% | not run | 5 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| SGD | FA | grouped_components | 42 | 50% / 35% / 25% / 50% | not run | 24 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| XGBoost | FA | grouped_components | 42 | 50% / 34% / 0% / 0% | not run | 15 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| LogitBoost | FA | grouped_components | 42 | 49% / 33% / 0% / 0% | not run | 35 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| PaRSEL | FA | grouped_components | 42 | 50% / 0% / 0% / 0% | not run | 10 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ; our primary comparison uses labelled surrogate meta-learner |
| PaRSEL | FA | grouped_true_meta | 42 | 50% / 0% / 0% / 0% | not run | 10 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ; our primary comparison uses true LogitBoost meta-learner |

Historical and matched paper-protocol variants: [generated Table 11](generated/paper_table_11.md).

### Published Table 12: current component comparison

Values: accuracy / F1 / precision / recall. Our F1 is binary; the paper's averaging conventions are not fully specified. Paper times are raw printed strings; our fit timers and hardware differ.

| Model | Reducer | Variant | Seed | Paper (%) | Ours (%) | Paper time | Our seconds | Status | Run key | Note |
|---|---|---|---:|---|---|---|---|---|---|---|
| PAC | LDA | grouped_components | 42 | 92% / 94% / 92% / 94% | not run | 15 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ; re-implementation, not reference code; source size differs; sampling status requires recorded class counts |
| Ridge | LDA | grouped_components | 42 | 79% / 86% / 53% / 60% | not run | 12 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ; re-implementation, not reference code; source size differs; sampling status requires recorded class counts |
| SGD | LDA | grouped_components | 42 | 81% / 88% / 97% / 81% | not run | 10 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ; re-implementation, not reference code; source size differs; sampling status requires recorded class counts |
| XGBoost | LDA | grouped_components | 42 | 79% / 86% / 52% / 59% | 72.9234% / 72.2900% / 73.9716% / 70.6832% | 15 sec | 17.86110451600007 | ok | COMPONENT:heart:21a705d23381b0dfd6a6416da701b490744f1fc3b47e9ff3db3968c420ffa10c:XGBoost:ProWRAS_reimplementation:LDA:LogitBoost_surrogate:PAC,Ridge,SGD,XGBoost:seed42:components_v1 | similar configuration, not exact replication; split/parameters may differ; re-implementation, not reference code; source size differs; sampling status requires recorded class counts; sampling was skipped by the near-balanced policy; unchanged class counts; no evidence of sampling benefit |
| LogitBoost | LDA | grouped_components | 42 | 79% / 86% / 54% / 60% | not run | 14 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ; re-implementation, not reference code; source size differs; sampling status requires recorded class counts |
| PaRSEL | LDA | grouped_components | 42 | 98% / 95% / 94% / 97% | 72.6448% / 71.7635% / 74.1017% / 69.5683% | 10 sec | 79.24612517600008 | ok | COMPONENT:heart:21a705d23381b0dfd6a6416da701b490744f1fc3b47e9ff3db3968c420ffa10c:PaRSEL:ProWRAS_reimplementation:LDA:LogitBoost_surrogate:PAC,Ridge,SGD,XGBoost:seed42:components_v1 | similar configuration, not exact replication; split/parameters may differ; re-implementation, not reference code; our primary comparison uses labelled surrogate meta-learner; source size differs; sampling status requires recorded class counts; sampling was skipped by the near-balanced policy; unchanged class counts; no evidence of sampling benefit |
| PaRSEL | LDA | grouped_true_meta | 42 | 98% / 95% / 94% / 97% | 72.9805% / 71.7581% / 75.1055% / 68.6964% | 10 sec | 32.596472076000055 | ok | COMPONENT:heart:21a705d23381b0dfd6a6416da701b490744f1fc3b47e9ff3db3968c420ffa10c:PaRSEL:ProWRAS_reimplementation:LDA:LogitBoost_true:PAC,Ridge,SGD,XGBoost:seed42:components_v1 | similar configuration, not exact replication; split/parameters may differ; re-implementation, not reference code; our primary comparison uses true LogitBoost meta-learner; source size differs; sampling status requires recorded class counts; sampling was skipped by the near-balanced policy; unchanged class counts; no evidence of sampling benefit |

Historical and matched paper-protocol variants: [generated Table 12](generated/paper_table_12.md).
<!-- GENERATED-PAPER-COMPARISON:END -->
