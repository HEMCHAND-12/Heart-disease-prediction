# Presentation pack verification

## Figure sources
- `e1_repeated_cv_ci.png` — results/extension_results.csv; docs/final_report.md Table 3
- `e2_confusion_matrices.png` — results/e2_test_scores.csv; docs/final_report.md Table 9
- `e2_operating_points.png` — results/e2_test_scores.csv; docs/final_report.md Table 9
- `e4_meta_learner_ci.png` — results/extension_results.csv; docs/final_report.md Table 5
- `e5_imbalance_strategy_ci.png` — results/extension_results.csv; docs/final_report.md Table 7
- `e6_brier_scores.png` — docs/final_report.md Table 14; results/e6_isotonic_thresholds.csv; results/e6_platt_thresholds.csv
- `e6_isotonic_reliability.png` — results/e6_isotonic_reliability.png
- `e6_platt_reliability.png` — results/e6_platt_reliability.png
- `e7_shap_dependence_age.png` — docs/figures/e7_shap_dependence_age.png (copied)
- `e7_shap_summary.png` — docs/figures/e7_shap_summary.png (copied)
- `e7_shap_waterfall.png` — docs/figures/e7_shap_waterfall.png (copied)
- `fa_sweep.png` — docs/final_report.md Table 13; results/phase1_fa_predictions.csv
- `final_diabetes_confusions.png` — results/final_model_test_predictions.csv; docs/final_report.md Table 15
- `final_diabetes_pr.png` — results/final_model_test_predictions.csv
- `final_diabetes_roc.png` — results/final_model_test_predictions.csv
- `final_heart_confusions.png` — results/heart_model_test_predictions.csv; docs/final_report.md Table 23
- `final_heart_pr.png` — results/heart_model_test_predictions.csv
- `final_heart_roc.png` — results/heart_model_test_predictions.csv
- `heart_table12_comparison.png` — docs/final_report.md Table 21; results/heart_experiments.csv
- `paper_inconsistencies.png` — results/comparison_to_paper.md; docs/final_report.md; docs/decisions.md; user task for ROS + RFE PAC observation.
- `phase1_grid_coverage.png` — results/all_runs.csv
- `project_progress.png` — docs/final_report.md Project status and Progress Snapshot
## Slide number sources
- Slide 1, “PaRSEL: critical reproduction and extension” — docs/final_report.md; docs/heart_data_audit.md
- Slide 2, “Team and scope” — docs/final_report.md; add team names before presenting.
- Slide 3, “The base paper and the data mismatch” — README.md; docs/final_report.md; docs/decisions.md.
- Slide 4, “Question and reproduction gaps” — docs/final_report.md; docs/decisions.md.
- Slide 5, “Leakage-aware pipeline” — docs/final_report.md Methodology; docs/decisions.md.
- Slide 6, “Diabetes results vs paper” — results/all_runs.csv; results/extension_results.csv; docs/final_report.md Tables 1–2, 15.
- Slide 7, “LDA and Factor Analysis findings” — results/all_runs.csv; results/phase1_fa_predictions.csv; docs/final_report.md Tables 10, 13.
- Slide 8, “Stacking vs meta-learner” — results/extension_results.csv; docs/final_report.md Table 5.
- Slide 9, “Extensions E1–E7” — results/extension_results.csv; docs/final_report.md Tables 3, 5, 7, 14; Project status.
- Slide 10, “Final diabetes model” — results/final_model_test_predictions.csv; docs/final_report.md Table 15.
- Slide 11, “Heart track vs Table 12” — results/heart_experiments.csv; results/heart_model_test_predictions.csv; docs/heart_data_audit.md; docs/final_report.md Table 21.
- Slide 12, “Final heart model and demo” — results/heart_model_test_predictions.csv; docs/final_report.md Table 23. Demo screenshots are intentionally a placeholder.
- Slide 13, “Limits” — docs/final_report.md Limitations; docs/heart_data_audit.md.
- Slide 14, “Progress so far” — docs/final_report.md Progress Snapshot. 83% is our transparent checklist calculation.
- Slide 15, “Next steps — replication and experiments” — user-provided task; docs/final_report.md Future Work; docs/decisions.md. All items are planned, not done.
- Slide 16, “Next steps — demo, report, viva” — user-provided task; docs/final_report.md Limitations and Progress Snapshot. These are planned.
- Slide 17, “References” — README.md; DOI: 10.1109/ACCESS.2023.3325681.

## Skipped requested figures

- Paper Table 8 SMOTE no-reduction exact cells are not available locally; figure (a) was skipped.
- Paper sampler-by-sampler LDA comparison values are not available locally; figure (b) was skipped.

## Report verifier result

`python -m scripts.verify_report_numbers` recomputed and checked 117 report values. Its only remaining mismatch is that the optional paper-protocol report grid is incomplete (57 of 1,152 rows); this presentation pack does not fill or alter that experiment.

## Integrity checks

- Slide deck has 17 sections and all displayed PNGs are embedded as base64 data URIs.
- Every PNG in `figures/` has a source note in its image or accompanying source map above.
- Report copies were copied from `docs/`; no source result, model, or report was edited.
- Numbers shown in charts and tables trace to the listed result CSVs or report tables.
