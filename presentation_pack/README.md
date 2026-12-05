# Presentation pack

Prepared for the presentation. Suggested order: slides 1–17, then speaker notes, QA, report copies, and source tables. The HTML deck embeds all images and navigates with the arrow keys.

## Contents in presentation order

1. `slides/presentation.html` — 17 self-contained slides (16:9), printable to PDF.
2. `figures/` — 22 PNGs; generated figures include a source line, and `figures/SOURCES.md` records the source for every figure.
3. `tables/` — report tables as CSV and Markdown, plus headline and grid/failure summaries.
4. `notes/speaker_notes.md`, `notes/qa_prep.md`, `notes/next_steps.md`.
5. `report/` — final report, existing PDF, heart audit, and decisions.
6. `VERIFY.md` — figure and slide number provenance.

## Figures included (22 PNGs)

- `e1_repeated_cv_ci.png`
- `e2_confusion_matrices.png`
- `e2_operating_points.png`
- `e4_meta_learner_ci.png`
- `e5_imbalance_strategy_ci.png`
- `e6_brier_scores.png`
- `e6_isotonic_reliability.png`
- `e6_platt_reliability.png`
- `e7_shap_dependence_age.png`
- `e7_shap_summary.png`
- `e7_shap_waterfall.png`
- `fa_sweep.png`
- `final_diabetes_confusions.png`
- `final_diabetes_pr.png`
- `final_diabetes_roc.png`
- `final_heart_confusions.png`
- `final_heart_pr.png`
- `final_heart_roc.png`
- `heart_table12_comparison.png`
- `paper_inconsistencies.png`
- `phase1_grid_coverage.png`
- `project_progress.png`

Also included: `tables/paper_inconsistencies.csv` and `.md`, with the slide-ready summary figure `paper_inconsistencies.png`.

## Missing or approximated

- Skipped requested figure (a): the exact paper Table 8 SMOTE no-reduction cells are not available as reliable local numeric data, so a three-way comparison would require guessing. Headline context remains in the editable table and the report.
- Skipped requested figure (b): local results contain our LDA results for ROS, SMOTE, and ADASYN, but not the paper’s sampler-by-sampler LDA values. The comparison chart is omitted rather than estimating paper cells.
- The report does not state a project completion percentage. The progress figure and slide show 10/12 listed work areas (83%), calculated from the explicit completed/pending checklist; this is a pack-derived checklist view, not a reported project metric.
- Demo screenshots are placeholders for the presenter to add.
- The paper inconsistency summary uses the findings stated in `results/comparison_to_paper.md` and `docs/decisions.md`; exact original paper rows are not in a separate local data file.
- `python-pptx` is unavailable in the active environment; no installation was attempted.

## Generated evidence refresh

`PYTHONPATH=. python -m scripts.paper_comparison --refresh` rebuilds the HTML deck and Markdown report copy from generated comparison outputs. The original figure assets and PDF snapshots remain historical and are not refreshed by this command. The new HTML deck labels missing evaluations as planned/not run until ledger rows exist; implementation tests are not project results. Optional Word export uses `python -m scripts.export_word`; python-docx is currently missing.
