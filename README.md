# A Leakage-Free Stacking Framework for Diabetes Risk Prediction: Critical Evaluation and Extension of PaRSEL

This project critically reproduces the main experiments of Noor et al. (IEEE
Access, 2023) on the diabetes dataset matching the paper's reported features
and class counts, then extends the evaluation with leakage controls, validation
thresholds, calibration and statistical comparisons. The paper's title says
“heart disease,” but its main-table dataset is the diabetes prediction data;
the word “diabetes” does not appear in the paper. A separate cardiovascular
track uses the tracked 70,000-row `data/cardio_train.csv` and is reported as an
extension against Table 12. No two datasets are merged.

The repository name refers to heart disease, while the paper's main experiment
data is diabetes. Results for the two tasks are kept separate. This is
reproduction and extension work, not an authorship or clinical claim.

## Setup

Use Python and the dependencies listed in `requirements.txt`:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

No optional sampler is silently substituted when unavailable. The paper's
ProWRAS implementation requires an optional dependency that currently fails
to import in this environment; affected results are labeled unavailable.

## Run the demo

With the saved model artifacts available, launch Streamlit from the repository
root:

```bash
streamlit run app.py
```

Choose **Diabetes risk** or **Heart disease risk**. Each option loads its own
saved pipeline, including the fitted preprocessing and frozen thresholds. Both
screens show the model score, selected threshold, and predicted class; scores
are not described as calibrated probabilities.

The diabetes screen uses the training dataset's gender and smoking-history
labels, with Yes/No controls for hypertension and heart disease. Its help text
notes that “Other” gender is rare in the training data. The heart screen uses
readable labels for gender, cholesterol, glucose, smoking, alcohol, and
physical activity. Gender's Woman/Man numeric mapping is an inference from the
dataset codes because the source does not document their meaning. Before
scoring, it warns and blocks prediction unless height is 100–250 cm, weight is
20–300 kg, systolic pressure is 60–250 mmHg, diastolic pressure is 30–150 mmHg,
and diastolic pressure is lower than systolic. It does not silently adjust
entered values.

The notice “For educational use only, not a medical diagnosis. Trained on a
public dataset.” remains visible on both screens. See
[`docs/demo_script.md`](docs/demo_script.md) for the walkthrough.

## Experiments and checks

Useful Make targets:

```bash
make status       # inspect workers and append-only result counts
make baseline     # paper-parameter diabetes baseline
make experiments  # resume the checkpointed Phase 1 queue
make test         # project test suite
```

The heart track has explicit commands:

```bash
make heart-split
make heart-paper
make heart-final
```

The source `data/cardio_train.csv` is read-only. The split command creates a
seed-42 stratified 80/20 variant under `splits/heart_cardio_*`; the paper and
final commands fit preprocessing and models on training rows only and use
`results/heart_experiments.csv` as an append-only ledger. Long fits run in
killable child processes with a 600-second limit. Do not combine heart and
diabetes result rows or datasets.

## Fresh checkout and generated files

The original diabetes and cardiovascular sources under `data/`, both final
model pipelines under `models/`, their model cards, and the saved demo parity
rows are tracked. A clean checkout therefore has the data and artifacts
needed to run the demo, tests, and report-number verifier without loose files
from the project root.

The heart split files `splits/heart_cardio_train.csv` and
`splits/heart_cardio_test.csv` are generated and gitignored. Recreate them from
the tracked cardiovascular source with `make heart-split`. Other ignored logs,
caches, and virtual-environment files are runtime outputs, not inputs required
to reproduce the committed results. Root-level loose copies of the datasets
are not used; use the tracked files under `data/`.

For development checks:

```bash
make test
.venv/bin/ruff check .
```

## Relation to the base paper

### Follows the paper

The work is credited to Noor, Javaid, Alrajeh, Mansoor, Khaqan, and Bouk's
PaRSEL paper. Phase 1 evaluates the paper's named stack and the requested
balancing and reduction comparisons on the dataset whose reported features
and class counts match the paper's main tables. We use a documented
LogitBoost-style gradient-boosting surrogate because the paper does not specify
a reproducible canonical implementation. This is a reproduction attempt, with
reported failed and unavailable configurations preserved.

The paper's Table 12 cardiovascular claim is evaluated separately with the
tracked cardio source. Its 70,000 rows are retained rather than sampled to
Table 12's approximate 50,000. The available ProWRAS method is marked
unavailable; the classes in this source are nearly balanced, so resampling is
skipped as a no-op. Table 12 comparisons are labeled according to their
configuration and data comparability.

The main diabetes results are the **reproduction of the paper's main tables
(data matches the diabetes dataset)**. The paper's main-table feature set and
class counts match the diabetes source, even though the paper's title says
heart disease; the word “diabetes” never appears in the paper.

### Our contributions

Our extensions include train-only preprocessing, fold-local out-of-fold
stacking, group-safe splits where duplicate predictors require it, paired
McNemar and DeLong tests, frozen operating thresholds, calibration analyses,
SHAP and subgroup summaries, final saved pipelines, and a two-task demo. These
are project contributions and should not be attributed to the paper.

## Limitations

The paper omits details needed for exact replication, and the additive
logistic gradient-boosting meta-learner is a documented surrogate. The
specialized ProWRAS implementation was unavailable. The heart source has
70,000 rows rather than Table 12's approximate 50,000, and its final screening
threshold has low specificity (40.55% on the held-out test set). The diabetes
screening threshold also lowers specificity to 91.93%. Heart-model CV
timeouts required a documented fallback candidate. The datasets are
observational, and neither demo is for clinical use.

## Heart Disease Table 12 Extension

This track uses only the tracked, semicolon-separated `data/cardio_train.csv`
with its original `cardio` target. The source has 70,000 rows and 11 predictors
after removing the identifier and target, compared with Table 12's approximate
50,000 rows and 11 features. No rows are sampled down. The classes are already
nearly balanced, so ROS, SMOTE, and ADASYN are skipped as no-ops; no balancing
benefit is claimed. ProWRAS is marked unavailable because its package cannot
be imported in the current environment. The split, audit flags, Table 12
comparison, and final heart model results are documented in
[`docs/heart_data_audit.md`](docs/heart_data_audit.md) and
[`docs/final_report.md`](docs/final_report.md). The cardiovascular extension
and diabetes reproduction use separate data, splits, model artifacts, and
result ledgers.

Training-only CV selected the standalone LogitBoost-style surrogate with RFE
for the heart demo after higher-ranked XGBoost/PaRSEL candidates exceeded the
600-second fit limit. The saved pipeline uses validation-frozen max-F1 and
recall-target thresholds. Its one-time held-out test accuracy was 70.53% at
the default threshold, well below Table 12's reported 98%; the exact
comparison, remaining metrics, and timeout records are in the report and
append-only ledger. This is not the full PaRSEL stack or a configuration-
matched reproduction of ProWRAS + LDA.

## Repository map

- `data/`: tracked original diabetes and cardiovascular sources.
- `scripts/`: experiment runners, model fitting, analysis, and verification.
- `splits/`: reproducible train/test variants generated from tracked sources.
- `models/`: serialized final pipelines and model cards.
- `results/`: append-only experiment CSVs, predictions, and generated results.
- `docs/`: decisions, audit notes, figures, and the final report.
- `tests/`: unit, parity, and app-import checks.

## Citation

Noor, A., Javaid, N., Alrajeh, N., Mansoor, B., Khaqan, A., & Bouk, S. H.
(2023). “Heart Disease Prediction Using Stacking Model With Balancing
Techniques and Dimensionality Reduction.” *IEEE Access*, 11.
[https://doi.org/10.1109/ACCESS.2023.3325681](https://doi.org/10.1109/ACCESS.2023.3325681).

## Code-and-test component checkpoint

The explicit new sampler keys `ProWRAS_reimplementation` and `LoRAS_reimplementation` are **re-implementation, not reference code**. MWMOTE and RWOS use the audited package implementations through adapters. `LogitBoost_true` implements binary Newton/weighted-least-squares LogitBoost; `LogitBoost_surrogate` remains the historical gradient-boosting comparison. LightGBM and CatBoost base definitions have pinned dependencies and small synthetic tests. These component tests are not new project evaluation results.

See [implementation notes](docs/component_implementations.md), [protocol validity](docs/protocols.md), and the [priority runbook with measured timing evidence](docs/RUNBOOK.md). `python -m scripts.component_experiments --suite prowras-lda` only prints a plan; an explicit `--execute` is required to fit new configurations. No long run was launched for this checkpoint.
