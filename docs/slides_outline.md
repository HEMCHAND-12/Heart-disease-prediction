# Presentation Outline

## Slide 1 — Title and scope

- Present the project as a critical reproduction and extension of Noor et al.'s PaRSEL work.
- Explain that the diabetes reproduction and cardiovascular extension use separate datasets and result ledgers.
- State the educational-use boundary.
- **Use:** Table 1, “Headline reported and measured performance for the diabetes and heart tracks.”

## Slide 2 — Base paper and dataset identity

- Noor et al.'s paper is titled as a heart-disease study.
- Its primary reported features and class counts match the diabetes prediction dataset.
- The paper itself never uses the word “diabetes.”
- **Use:** Table 2, “Diabetes Phase 1 baseline and final-model comparison against rounded paper claims.”

## Slide 3 — Gaps affecting reproduction

- Split, duplicate handling, outlier rules, and LogitBoost details are underspecified.
- Reported recall values are inconsistent in the paper.
- The project preserves failed and unavailable configurations rather than filling missing results.
- **Use:** Table 12, “Phase 1 failed rows grouped by recorded cause.”

## Slide 4 — Leakage-aware evaluation pipeline

- Split before preprocessing and fit transformations on training partitions only.
- Keep duplicate predictor groups together where required.
- Sample only inside training folds and create stacking meta-features out of fold.
- **Use:** Table 10, “Phase 1 sampler and reducer results compared with the paper.”

## Slide 5 — Diabetes Phase 1 baseline

- The fixed imbalanced test set has an 8.50% positive prevalence.
- The baseline reached 95.44% accuracy and 72.31% F1.
- The Phase 1 verdict is **partially reproduced: SGD at 2 components only** for the FA result.
- **Use:** Table 2 and Table 13, “Standalone Factor Analysis results by component count.”

## Slide 6 — E1 repeated-seed evaluation

- E1 summarizes seed-level results with 95% t-based confidence intervals.
- PaRSEL improves some precision/F1/ranking comparisons but has lower recall than screening-oriented standalone models.
- Paired tests do not imply that one operating point is clinically preferable.
- **Use:** Table 3 and Table 4.

## Slide 7 — E2 thresholds

- Max-F1 and recall-constrained thresholds were selected using training-side validation only.
- The diabetes screening threshold reached 87.06% recall on test, below its 0.90 validation target.
- Its specificity was 91.93%, compared with 99.80% at max-F1.
- **Use:** Table 9 and Table 15.

## Slide 8 — E4 and E5 model comparisons

- E4 compares LogitBoost-style, logistic regression, and weighted-average meta-learners.
- E5 compares class weighting, ROS, and SMOTE within training folds.
- Results are metric-specific; no universal best strategy is claimed.
- **Use:** Tables 5–8.

## Slide 9 — E6 calibration

- Platt and isotonic calibration were fitted from training-side validation scores.
- Isotonic calibration lowered the observed Brier score, while selected max-F1 predictions stayed unchanged.
- The evidence is descriptive and is not a candidate-matched CV comparison.
- **Use:** Table 14, “E6 held-out calibration metrics and threshold comparisons.”

## Slide 10 — E7 explainability and subgroups

- SHAP uses a deterministic 500-row held-out sample and a training-row background.
- Subgroup metrics are descriptive and show threshold-dependent differences by age band.
- The “Other” gender test group has only three examples, so it is not interpretable as a stable estimate.
- **Use:** Figures 1–3 and Table 17.

## Slide 11 — Heart data audit

- Use the tracked semicolon-separated `data/cardio_train.csv` and target `cardio` only.
- The source has 70,000 rows and 11 predictors, versus Table 12's approximate 50,000 rows and 11 features.
- The classes are already near 50/50; ROS, SMOTE, and ADASYN are no-ops, and no balancing benefit is claimed.
- **Use:** `docs/heart_data_audit.md` and Table 21.

## Slide 12 — Heart paper-style experiment

- The grid follows split, train-fitted reducer, train-only sampler where needed, fit, then untouched test evaluation.
- ProWRAS is unavailable; the exact Table 12 configuration cannot be run.
- The closest available PaRSEL + LDA row reached 71.52% accuracy.
- **Use:** Tables 18–21.

## Slide 13 — Final models and heart fallback

- Diabetes final model: SMOTE + four-base PaRSEL with a gradient-boosting surrogate meta-learner.
- Heart final model: standalone surrogate + RFE; the highest-CV candidate timed out during full training.
- The heart screening point reached 89.98% test recall with 40.55% specificity.
- **Use:** Tables 15, 22, and 23.

## Slide 14 — Two-model demo

- Select Diabetes risk or Heart disease risk in the Streamlit model selector.
- Enter values within the ranges shown from each model's training data.
- Compare the default max-F1 and screening thresholds, probability, threshold, and predicted class.
- **Use:** Tables 15 and 23 beside the running `streamlit run app.py` demo.

## Slide 15 — Limits and next work

- The paper's unspecified protocol and the surrogate implementation limit exact reproduction.
- The heart model is well below Table 12's 98% accuracy, and the screening threshold has low specificity.
- E3 ablations and E8 external Pima validation remain future work; neither is used to alter current test results.
- **Use:** Table 1 and the “Limitations” and “Future Work” sections of `docs/final_report.md`.
