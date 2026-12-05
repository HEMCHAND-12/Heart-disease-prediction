# Frozen tuning and external validation protocols

These implementations are ready for user-terminal execution; no project tuning or Pima evaluation was run for this code-only change. Synthetic tests are not evidence of predictive performance.

## J8: training_search_v1

The committed `configs/training_search_v1.json` freezes the candidate bank, grouped outer split, grouped CV and inner stack folds, AP scoring, tie rule, threshold, seeds and per-fit timeouts. It contains eight candidates and a budget of 24 CV fits plus one selected final test fit per track. The candidates cover PAC, Ridge, SGD, two XGBoost settings, true LogitBoost, and two true-LogitBoost stacks with explicit base overrides. This is a small declared search, not exhaustive tuning or a claim of matching the paper's unspecified tuning budget. Best means **best mean training-CV AP within this frozen bank**, never best test accuracy.

Before any fitting, a manifest stores the exact config, source hash, code hash and library versions. Resume rejects a changed manifest/environment; it never mixes checkpoints from different implementations. Each candidate/fold has a durable pre-fit marker and one terminal row in `results/tuning_cv.csv`. Group identity uses original predictor tuples, including conflicting-label groups. A stack's inner OOF preprocessing, reducer and sampler are refitted inside its grouped fit folds. No held-out label is an argument to `fit_predict`; evaluation labels are used only after producing its scores. All estimator settings come from the frozen file.

Failed CV fits remain failed and exclude that candidate from selection; no alternate sampler or learner is silently substituted. An interrupted fold without a terminal row blocks default resume. A fresh explicit `--retry-version` resumes unscored folds while reusing terminal CV rows. Duplicate terminal checkpoints are an integrity error, not an invitation to choose the best value.

All CV attempts finish before final selection. Ties follow candidate-file order. Threshold 0.5 is fixed in the config, not selected from the project test set. Only then does `results/tuning_final_attempts/` receive the final-attempt marker, including selected candidate and exact CV evidence keys. `results/tuning_results.csv` records one final evaluation per search/track. Once terminal, the same frozen search cannot be rescored by changing a recovery version. A changed search is a separately prespecified study; it must never be designed from prior test feedback. No existing final demo pipeline is replaced.

Each standalone fit has a 600-second cap; each stack fit has a 1,800-second cap. These are per-fold/final-fit caps, not an overall search ETA. The parent orchestrates checkpointed children so a restart does not repeat completed folds. An entire search may exceed one cell's cap. CV scores and final test metrics are kept in separate ledgers.

```bash
PYTHONPATH=. python -m scripts.run_queue --dry-run --only J8
PYTHONPATH=. python -m scripts.run_queue --run --only J8 --stop-on-error
# Only after inspecting an interrupted unscored attempt:
PYTHONPATH=. python -m scripts.run_queue --run --only J8 --retry-version search_recovery_YYYYMMDD --stop-on-error
```

J8 does not depend on test-ledger rankings or successful completion of the full J7 grid. Its candidate bank is already frozen. Actual full-size runtime, selected model and held-out results are unknown until user execution.

## J9: diabetes_shared_features_v1

This is a **different model**, not `models/final_model.joblib`, and not validation of the final eight-feature diabetes model. The frozen config is `configs/diabetes_shared_features_v1.json`. It uses only age, BMI and glucose, with a fixed logistic-regression pipeline. No HbA1c, smoking history or other absent predictor is invented, inferred or filled in to satisfy the old model.

The development columns are `age`, `bmi` and `blood_glucose_level`. Pima is read in its native nine-column schema, either headerless in the documented order or with the exact configured header names. Only its Age/BMI/Glucose columns enter the reduced pipeline. Binary observed Outcome is required. The native other columns are retained at input validation; the source file is never rewritten. Missing or zero BMI/glucose become missing values under a fixed policy in both domains. Median imputation and standardisation are learned solely from development training rows. There is no fitting on Pima, and no external-driven hyperparameter or threshold choice.

Development training uses the first grouped split on the three shared predictors, preserving duplicate and conflicting-label groups. The development holdout remains reserved and is not scored by this experiment. Threshold 0.5 is frozen. External prediction uses one vector guarded by the queue's durable external-attempt marker. The separate artifact lives under `models/shared_feature_models/` with the run-key hash; the final model is not loaded or overwritten. The result row retains source/config hashes, feature names, warning text and artifact location.

**Measurement mismatch:** Pima Glucose is two-hour OGTT plasma glucose according to its [dataset description](https://www.openml.org/search?id=46254&type=data); the development source's `blood_glucose_level` has no verified equivalent test definition. Matching a feature name does not establish matching physiology, units, measurement timing, inclusion criteria or diagnosis. Pima's cohort also differs from the development population. This is a transfer experiment across measurement and population shift, with limited comparability; it does not establish clinical validity. Common-feature tuple coincidences are counted and reported, not used to remove training rows or cherry-pick external cases. Coincident triples do not establish patient identity; subject-level independence cannot be certified from these files alone.

J9's implementation/schema blocker is resolved. Its **current data blocker remains**: `data/pima.csv` and its provenance manifest have not been supplied or authenticated here. No automatic download or predictor adaptation is performed. Supply the original native numeric dataset and document the actual source used:

```json
{
  "source_url": "the actual source URL used for this file",
  "sha256": "SHA-256 of data/pima.csv"
}
```

Save that as `data/pima.provenance.json`. Hash checking protects the recorded file, but is not independent proof that a downloaded dataset is authentic. Validate its source and cohort definition before execution.

```bash
sha256sum data/pima.csv
PYTHONPATH=. python -m scripts.run_queue --list
PYTHONPATH=. python -m scripts.run_queue --dry-run --only J9
PYTHONPATH=. python -m scripts.run_queue --run --only J9 --stop-on-error
```

External results append to `results/external_validation.csv`. No actual Pima result, full-size runtime or Word rendering is claimed for this code-only change.

## Comparison/report refresh and optional Word export

The source-hashed catalog `configs/paper_tables_3_12.json` contains a visual transcription of the supplied paper's Tables 3–12, PDF pages 12–16. It preserves table values, even when inconsistent with narrative or binary-metric relationships. Raw time strings include apparent typographical oddities; they are not silently corrected. Different averaging conventions, hardware, split choices, sampler implementations and source size limit direct comparability.

```bash
PYTHONPATH=. python -m scripts.paper_comparison --refresh
python -m scripts.export_word --source docs/final_report.md --output docs/export/final_report.docx
```

The builder writes CSV/Markdown per paper table and a JSON source manifest under `docs/generated/`. Component, historical, tuned and literal/corrected protocol variants remain separate. Missing cells read `not run`; unavailable/interrupted evidence is `blocked`, failed fits are `failed`, and duplicate matched rows are blocked rather than ranked by test score. Only a selected J8 candidate has a final test value; CV validation scores never populate paper test cells. Protocol A is labelled **paper protocol - not a valid generalisation estimate**. C provenance must indicate grouped train-only fitting with zero predictor overlap.

Queue exit, including an interrupt, attempts the read-only refresh after preserving fit checkpoints. Refresh failures are logged and never cause a scored fit to be retried. `docs/final_report.md`, `docs/heart_target_review.md`, the report-pack Markdown copy and the HTML slides use generated outputs. Earlier report sections remain explicitly historical. The HTML deck reports evaluation as planned/not run until ledger evidence exists; code existence alone does not complete E3/E8. Existing PDF snapshots and old figure files are historical and are not regenerated by this command.

Word export is implemented but currently unavailable because optional **python-docx** is not installed. The command fails with an installation instruction before producing a fake/empty file. Install locally with `python -m pip install python-docx` if a Word document is required. Actual Word layout/rendering has not been verified here.
