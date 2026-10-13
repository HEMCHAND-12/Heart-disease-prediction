# Speaker notes

Each section is written as a roughly one-minute speaking script. Verify the listed source documents before presenting.

## Slide 1 — PaRSEL: critical reproduction and extension

Today I’ll present a critical reproduction of Noor and colleagues’ PaRSEL study and the extensions we completed. The central finding is that the paper’s main table data matches a diabetes dataset even though the paper is titled as a heart disease study. We therefore keep that main-table investigation separate from our cardiovascular extension. The work focuses on leakage-aware evaluation, preserving failures and limits, and reporting where values agree or differ. These are research results on public observational datasets; the demo is educational and not a medical decision system. The team names can be added before presenting. Sources: docs/final_report.md and docs/heart_data_audit.md.

## Slide 2 — Team and scope

This project has two clearly separated tracks. The primary track examines the paper’s main experiments on the dataset matching its feature set and class counts. The other track uses a tracked cardiovascular dataset to compare with Table 12. The same model, split, or score should not be assumed to apply across both tasks. We will first explain the paper and dataset mismatch, then our evaluation process, the diabetes findings, the extensions and final models, and finally the limitations and next steps. Add your team names to the slide before the presentation. Sources: README.md, docs/final_report.md.

## Slide 3 — The base paper and the data mismatch

The paper title describes heart disease, but its reported primary feature set and class counts match the diabetes prediction source. The project’s audit and decisions document this identity finding, including the important point that the word diabetes does not occur in the paper. That means our main reproduction is a study of the paper’s main tables using the matching diabetes dataset. The cardiovascular experiment is a distinct extension, and we do not merge datasets or treat the two model scores as directly comparable. Sources: README.md, docs/final_report.md, docs/decisions.md.

## Slide 4 — Question and reproduction gaps

The paper omits details needed to recreate every step exactly, including the split, duplicate handling, outlier rules, and a complete canonical LogitBoost implementation. It also contains metric combinations that merit scrutiny. This table summarizes four reported inconsistencies without trying to repair missing cells or calculate replacement values. The paper’s detailed model tables are rasterized in the supplied copy, so cell-level extraction is not reliable. We preserve that uncertainty and compare rounded claims with our saved experiments. The appendix table files include the same summary in editable CSV and Markdown. Sources: results/comparison_to_paper.md, docs/final_report.md, docs/decisions.md.

## Slide 5 — Leakage-aware pipeline

Our evaluation starts by splitting data, then fitting preprocessing and dimensionality reduction only on training partitions. Duplicate predictor groups are kept together when required. Sampling happens only in training folds, and the stacking layer learns from out-of-fold base predictions. The final test set is untouched until the selected pipeline and operating thresholds are frozen. This changes the exact protocol from unspecified paper details, so the result is a careful reproduction attempt rather than a claim of exact replication. The saved result files retain the configurations and failures. Sources: docs/final_report.md methodology and docs/decisions.md.

## Slide 6 — Diabetes results vs paper

On the diabetes test set, the paper-parameter ROS baseline reached 95.44 percent accuracy and 72.31 percent F1. Our final SMOTE plus PaRSEL model reached 96.95 percent accuracy and 78.64 percent F1 at its max-F1 threshold, with 66.18 percent recall. The paper’s approximate claims are shown beside these values, but the split and pipeline differ, so this is not a matched benchmark. Precision and recall also tell a different story from accuracy alone. Read the paired table as measured agreement and disagreement, not proof of clinical superiority. Sources: results/all_runs.csv, results/extension_results.csv, docs/final_report.md Tables 1, 2 and 15.

## Slide 7 — LDA and Factor Analysis findings

The LDA comparison highlights a large drop in the measured ROS plus LDA PaRSEL result. The report also describes a diagnostic showing a finite one-dimensional binary projection, which supports information compression rather than a malformed input. The saved grid does not give a complete three-sampler LDA comparison, so unavailable cells are clearly marked instead of filled. The Factor Analysis sweep is more complete: among the five standalone learners, SGD at two components reached 48.92 percent accuracy while the other models did not show the same collapse. This is partial reproduction of the paper’s FA observation. Sources: results/all_runs.csv, results/phase1_fa_predictions.csv, docs/final_report.md Tables 10 and 13.

## Slide 8 — Stacking vs meta-learner

E4 changed the stack’s meta-learner while reusing the same out-of-fold base-model cache. The LogitBoost-style option reached 0.8067 mean F1 across CV, logistic regression reached 0.7908, and weighted averaging reached 0.7314. These scores show that the meta-learner matters and that a more elaborate stack is not guaranteed to win. E4 also compared fixed-test predictions, but our interpretation remains metric-specific and limited to this split. The F1 intervals shown are calculated from saved seed summaries. Sources: results/extension_results.csv and docs/final_report.md Tables 5 and 6.

## Slide 9 — Extensions E1–E7

The extension set includes E1 repeated-seed evaluation, E2 threshold selection, E4 meta-learners, E5 imbalance strategies, E6 calibration, and E7 explanations and subgroup summaries. E3 stronger base-model ablations and E8 external Pima validation remain planned. For example, E1 PaRSEL’s mean F1 was 0.7836 with a 95 percent interval from 0.7707 to 0.7965. E6 Brier scores were 0.03889 uncalibrated, 0.03976 with Platt scaling, and 0.03749 with isotonic calibration; this is descriptive evidence from one held-out split. The calibration plots show observed reliability for existing saved scores. These analyses give more context than a single accuracy number, but they do not erase single-split uncertainty for final test results. Sources: results/extension_results.csv; results/e6_isotonic_thresholds.csv; results/e6_platt_thresholds.csv; docs/final_report.md Tables 3, 5, 7 and 14.

## Slide 10 — Final diabetes model

The final diabetes model is the selected SMOTE plus four-base PaRSEL stack using a documented gradient-boosting surrogate for the unspecified LogitBoost step. Its max-F1 threshold was frozen from training-side validation. On the untouched test set, the F1 was 0.786438. A separate screening threshold produced 0.870588 recall and 0.919294 specificity, lower than its validation recall target. The ROC and precision-recall curves summarize ranking; the two confusion matrices show how changing the threshold changes errors. Scores are not presented as calibrated clinical probabilities. Sources: results/final_model_test_predictions.csv and docs/final_report.md Table 15.

## Slide 11 — Heart track vs Table 12

The heart extension uses a separate 70,000-row cardiovascular source. Table 12 reports about 98 percent accuracy for ProWRAS plus LDA, but ProWRAS is unavailable in our environment. The closest available PaRSEL plus LDA result reached 71.52 percent accuracy, while the final standalone surrogate plus RFE reached 70.53 percent. Table 12 describes about 50,000 rows, so source size differs as well. This is not a configuration-matched replication. The correct takeaway is the gap and the documented limits, not an unsupported explanation for why the gap occurred. Sources: results/heart_experiments.csv, results/heart_model_test_predictions.csv, docs/heart_data_audit.md, docs/final_report.md Table 21.

## Slide 12 — Final heart model and demo

The selected heart model is a standalone LogitBoost-style surrogate plus RFE. Higher-ranked candidates timed out during required training fits; the fallback was selected using training-side CV evidence, not test performance. At the screening threshold the test recall was 89.98 percent but specificity was only 40.55 percent, which means many negative cases were flagged. The demo screenshot area is intentionally reserved for screenshots that you will add. When showing the app, explain the threshold, score, and predicted class, and keep the educational-use notice visible. Sources: results/heart_model_test_predictions.csv, docs/final_report.md Table 23, models/heart_model_card.json.

## Slide 13 — Limits

Several limits shape our conclusions: the base paper leaves protocol choices unclear; our gradient-boosting component is a documented surrogate; specialized samplers are unavailable; and the heart experiment cannot reproduce the ProWRAS plus LDA cell. Final model evaluation uses one untouched split, while repeated CV stability evidence exists for selected extensions. The heart screening operating point also has low specificity. These points are not footnotes to hide; they explain what the results can and cannot establish. This remains an educational project, not a clinical system. Sources: docs/final_report.md Limitations and docs/heart_data_audit.md.

## Slide 14 — Progress so far

The report does not publish a project completion percentage, so this slide uses an explicit checklist calculation. Ten of twelve areas listed in the progress snapshot are complete, which is 83 percent under this simple count. E3 and E8 are pending. This number describes progress across listed work areas, not scientific completeness or a reported project metric. The chart uses the same checklist in the written pack, so it can be updated if status changes before the presentation. Sources: docs/final_report.md Project status and Progress Snapshot; the percentage is calculated from that checklist.

## Slide 15 — Next steps — replication and experiments

The next analytical steps are all planned, not completed. They include finishing the full balancer and reducer grid, obtaining true LogitBoost and the four specialized samplers in a separate environment, evaluating tuned ProWRAS plus LDA, and testing the reduce-before-split and plain random-split protocols. We also plan E3 with LightGBM and CatBoost and E8 with external Pima validation. These runs should be kept separate from current model selection and documented with their own limitations. Sources: the requested next-steps list, docs/final_report.md Future Work, and docs/decisions.md.

## Slide 16 — Next steps — demo, report, viva

There is also practical presentation work planned: improve demo labels and input validation, review the guide, export the report to Word and PDF, and prepare the viva. Our conclusion is bounded: some of the paper’s broad patterns are partially reproduced, including the isolated FA SGD collapse, while several headline values differ and the exact heart Table 12 cell remains unavailable. The project contributes a leakage-aware evaluation and a separate two-task demo, with failures and uncertainty preserved. The screenshots and app walkthrough are yours to add and test. Sources: requested next-steps list and docs/final_report.md.

## Slide 17 — References

The cited work is Noor, Javaid, Alrajeh, Mansoor, Khaqan, and Bouk, published in IEEE Access in 2023 under the title shown. The DOI is 10.1109/ACCESS.2023.3325681. The work we present credits that paper as the source method and separates our own leakage controls, extensions, threshold work, calibration, explainability, and demo as project contributions. This closes the talk. Be ready to explain that the main-table dataset identity is inferred from matching features and class counts, while the heart track uses a separate tracked cardiovascular source. Source: README.md and docs/final_report.md References.
