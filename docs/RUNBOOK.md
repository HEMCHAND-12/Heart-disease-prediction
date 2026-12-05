# Master-task runbook — code-and-test checkpoint, 2026-12-03

No new long experiment was launched in this pass. The prior protocol worker was stopped to respect code-and-test-only work; its marker is retained. The ledger already contains all 12 clean_v2 configurations (24 operating-point rows, not 24 independent fits). Resume experiments only when requested. Commands below are instructions for that later execution, not claims of completed runs. Never push automatically, delete ledger rows, clear interrupted markers, or run concurrent writers against one ledger.

## Setup and checks

From `/home/hemchand/Major project`:

```bash
.venv/bin/python -m pip install lightgbm==4.7.0 catboost==1.2.10
.venv/bin/python -m pytest -q
PYTHONPATH=. .venv/bin/python scripts/verify_report_numbers.py
PYTHONPATH=. .venv/bin/python scripts/master_audit.py
PYTHONPATH=. .venv/bin/python scripts/report_fit_timings.py
```

Checkpoint verification: 68 tests passed; targeted Ruff checks and `pip check` passed. The two new pinned dependencies were installed and tested in this pass. The verifier still fails for 68 duplicate legacy clean_v1 run-key rows and an incomplete legacy protocol grid (59/1,152). Do not delete or relabel rows to hide these failures. Corrected rows are a separate grid. See [protocols.md](protocols.md) for validity and [component_implementations.md](component_implementations.md) for algorithm choices and remaining limits.

## Execution priority

1. Audit clean_v2 remainder and blocked attempts.
2. ProWRAS reimplementation + LDA, both tracks.
3. True LogitBoost, with the explicitly labelled surrogate comparator.
4. E3: LightGBM and CatBoost added to the base layer.
5. Full eight-balancer grid, both tracks.
6. Protocol grids, after the main leakage-free evidence.

The new component entry point defaults to **plan only**, loads no dataset in that mode, and requires `--execute` to fit. Always inspect the plan first. `--limit 1` bounds executed new rows globally across selected tracks. Defaults are fixed, not tuned. The component ledger is separate from historical ledgers. The shared surrogate ProWRAS/LDA configuration is deduplicated across suites.

### 1. clean_v2 remainder

```bash
PYTHONPATH=. .venv/bin/python scripts/master_audit.py
PYTHONPATH=. .venv/bin/python scripts/heart_clean_v2.py --stack-timeout 1800
```

At this checkpoint, all 12 model/reducer/population configurations have scores, so no repeat is needed. Existing attempt markers are skipped. The formerly blocked raw PaRSEL/RFE cell completed under `clean_v2_recovery_20261203`; do not resubmit it. The original interrupted key remains preserved. If a future genuinely unscored interruption occurs, specify that one population/model/reducer and a fresh explicit `--run-version`; never repeat already-scored fits. clean_v2 stack OOF grouping remains a documented limitation, so completed does not mean fully compliant with every new fold rule.

### 2. ProWRAS reimplementation + LDA, both tracks

```bash
PYTHONPATH=. .venv/bin/python scripts/component_experiments.py --suite prowras-lda --track both
PYTHONPATH=. .venv/bin/python scripts/component_experiments.py --suite prowras-lda --track both --execute
```

This is two grouped, fold-local PaRSEL configurations with the historical labelled surrogate meta-learner. New sampler keys explicitly say `ProWRAS_reimplementation`. No component benchmark duration has been measured: diabetes historical PaRSEL/LDA timings below are a proxy, not a measured ProWRAS estimate; the heart source normally skips balancing within the documented 1% tolerance. Budget up to the 1,800-second stack fit limit per row, plus preparation.

### 3. True LogitBoost versus the surrogate

```bash
PYTHONPATH=. .venv/bin/python scripts/component_experiments.py --suite true-logitboost --track both
PYTHONPATH=. .venv/bin/python scripts/component_experiments.py --suite true-logitboost --track both --execute
```

Uses the same ProWRAS/LDA configuration with `LogitBoost_surrogate` and `LogitBoost_true` separately. A completed surrogate comparator from priority 2 is skipped. True LogitBoost has no project-ledger fit_seconds yet; do not quote its unit-test runtime as a project-row estimate. Use historical stack durations only for a provisional budget; maximum is 1,800 seconds per stack row plus preparation. This implements comparison, not CV tuning.

### 4. E3 base-layer extension

```bash
PYTHONPATH=. .venv/bin/python scripts/component_experiments.py --suite e3 --track both
PYTHONPATH=. .venv/bin/python scripts/component_experiments.py --suite e3 --track both --execute
```

The base layer is PAC/Ridge/SGD/XGBoost/LightGBM/CatBoost, ROS and no reduction, with the surrogate meta-learner held fixed. Definitions have pinned versions and deterministic CPU settings. There are no E3 project durations yet; the four-base no-reduction stack timings are lower-complexity historical proxies only. Maximum is 1,800 seconds per stack row plus preparation. No test-dependent search or thresholds are introduced.

### 5. Full eight-balancer grid

```bash
PYTHONPATH=. .venv/bin/python scripts/component_experiments.py --suite full-grid --track both
PYTHONPATH=. .venv/bin/python scripts/component_experiments.py --suite full-grid --track both --execute
```

Plan contains 320 configurations: 8 samplers × 4 reducers × 5 models × 2 tracks. Samplers are ROS, SMOTE, ADASYN, Borderline-SMOTE, the explicitly labelled ProWRAS/LoRAS reimplementations and MWMOTE/RWOS package implementations. Individual standalone fits are capped at 600 seconds; stacks at 1,800. Heart class counts before/after are saved even for no-ops. Completed component configurations shared with earlier suites are skipped. These are new component-grid rows, not missing cells silently inserted into historical Phase 1.

### 6. Protocol queues

```bash
PYTHONPATH=. .venv/bin/python scripts/paper_protocol_replication.py both --protocol-set audited_v2 --stack-timeout 1800
PYTHONPATH=. .venv/bin/python scripts/paper_protocol_replication.py both --protocol-set legacy --stack-timeout 1800
PYTHONPATH=. .venv/bin/python scripts/paper_protocol_report.py --allow-partial
```

Run the corrected grid first. The legacy queue is optional diagnostic replication only, explicitly labelled **paper protocol - not a valid generalisation estimate**. Neither command implements the new eight-balancer component grid. Each protocol grid has 1,152 logical cells. With a 600-second standalone cap and 1,800-second stack cap its timeout-only upper bound is 256 hours plus preparation; this is a bound, not an expected duration. Use per-row measured timings below for provisional planning. Completed keys and interrupted pre-fit markers are skipped. The marker interrupted when this code-only pass stopped the previous worker is preserved; a new explicit `--run-version` can recover unscored attempts, while terminal configurations remain skipped.

## Duration evidence, read from ledgers

The following table uses only successful rows' `fit_seconds`. Cleaning uses one max-F1 row per fit, excluding the second operating-point row. Its timer includes validation and full-training work; protocol rows time their bounded preprocessing/model/scoring callable. Protocol groups mix samplers and legacy/corrected variants and are historical planning proxies, not estimates certified for every new method or corrected-C nested fit. Count, source hashes and exact contributing run keys are in [fit_timing_snapshot.json](fit_timing_snapshot.json). No new ProWRAS, true LogitBoost or E3 timing is claimed.

| Ledger | Track | Model | Reducer | n | Median seconds/row | Observed range (s) |
|---|---|---|---|---:|---:|---:|
| heart_clean_v2 | heart | LogitBoost_surrogate | RFE | 3 | 222.656 | 142.888–233.374 |
| heart_clean_v2 | heart | PaRSEL | LDA | 3 | 109.360 | 80.987–167.519 |
| heart_clean_v2 | heart | PaRSEL | RFE | 3 | 731.000 | 698.285–851.802 |
| heart_clean_v2 | heart | XGBoost | none | 3 | 0.925 | 0.900–1.187 |
| paper_protocol_replication | diabetes | LogitBoost_surrogate | LDA | 6 | 48.887 | 44.480–65.081 |
| paper_protocol_replication | diabetes | LogitBoost_surrogate | RFE | 6 | 103.124 | 75.848–154.459 |
| paper_protocol_replication | diabetes | LogitBoost_surrogate | none | 6 | 111.117 | 84.414–150.095 |
| paper_protocol_replication | diabetes | PAC | FA | 2 | 105.288 | 96.131–114.445 |
| paper_protocol_replication | diabetes | PAC | LDA | 6 | 0.675 | 0.571–0.971 |
| paper_protocol_replication | diabetes | PAC | RFE | 6 | 19.854 | 14.731–27.843 |
| paper_protocol_replication | diabetes | PAC | none | 6 | 0.850 | 0.666–2.282 |
| paper_protocol_replication | diabetes | PaRSEL | FA | 2 | 186.839 | 167.351–206.326 |
| paper_protocol_replication | diabetes | PaRSEL | LDA | 6 | 78.186 | 65.885–84.962 |
| paper_protocol_replication | diabetes | PaRSEL | RFE | 6 | 120.245 | 94.067–172.260 |
| paper_protocol_replication | diabetes | PaRSEL | none | 6 | 99.035 | 90.698–142.155 |
| paper_protocol_replication | diabetes | Ridge | FA | 2 | 110.639 | 106.920–114.358 |
| paper_protocol_replication | diabetes | Ridge | LDA | 6 | 0.813 | 0.658–1.171 |
| paper_protocol_replication | diabetes | Ridge | RFE | 6 | 20.635 | 14.797–28.628 |
| paper_protocol_replication | diabetes | Ridge | none | 6 | 1.389 | 1.055–1.993 |
| paper_protocol_replication | diabetes | SGD | FA | 2 | 120.222 | 115.183–125.261 |
| paper_protocol_replication | diabetes | SGD | LDA | 6 | 0.617 | 0.554–0.672 |
| paper_protocol_replication | diabetes | SGD | RFE | 6 | 19.941 | 16.855–28.694 |
| paper_protocol_replication | diabetes | SGD | none | 6 | 0.674 | 0.488–1.237 |
| paper_protocol_replication | diabetes | XGBoost | FA | 1 | 118.287 | 118.287–118.287 |
| paper_protocol_replication | diabetes | XGBoost | LDA | 6 | 0.879 | 0.873–1.025 |
| paper_protocol_replication | diabetes | XGBoost | RFE | 6 | 21.379 | 15.791–29.787 |
| paper_protocol_replication | diabetes | XGBoost | none | 6 | 0.983 | 0.746–1.541 |
| paper_protocol_replication | heart | PaRSEL | none | 1 | 124.100 | 124.100–124.100 |

## Resuming and checking a future execution

```bash
PYTHONPATH=. .venv/bin/python scripts/component_experiments.py --suite prowras-lda --track both --execute --limit 1
PYTHONPATH=. .venv/bin/python scripts/master_audit.py
.venv/bin/python -m pytest -q
PYTHONPATH=. .venv/bin/python scripts/verify_report_numbers.py
```

Component results go to `results/component_experiments.csv`; durable JSON attempts to `results/component_attempts/`. The marker precedes all fitting. Result rows retain code/source hashes, sampler provenance in their name, base/meta definitions, class counts, timeout and terminal errors. A marker with no terminal row blocks that exact key. Recovery uses a new explicit `--version components_recovery_YYYYMMDD` after inspecting the marker; never erase it. A successful configuration identity cannot be rescored by changing version or code hash. Recovery versions are for unscored attempts; genuinely different model configurations need distinct explicit identities. Do not retry in a loop if the execution host kills fits. Preserve logs and report incompleteness.

The existing complete-grid report renderer and verifier still expect the legacy grid; full corrected-grid and component-grid report integration is unfinished. `--allow-partial` publishes explicit incompleteness without waiving verifier checks. Training-CV hyperparameter tuning, E8 external validation, saved heart-pipeline cleaning options and final packaging remain unfinished master-task work. No new model performance is claimed by this code-and-test checkpoint.

## Code-only follow-up — 2026-12-05

No long runs were launched. `scripts/grouped_heart.py` adds the opt-in `GroupSafeHeartPaRSEL` class: raw identical predictor tuples stay together in every OOF partition, and the inherited preprocessor, reducer and sampler fit within each training fold. It rejects missing group predictors and folds lacking either class. The historical HeartPaRSEL split policy, saved model, thresholds and ledgers remain unchanged. No new grouped-stack result or deployment is claimed. Future training must use an explicitly new estimator/run identity; do not relabel clean_v2 scores.

Read-only evidence reporting now counts unique expected configurations, flags duplicate versions and unexpected cells, and calculates the fixed PaRSEL/ROS/LDA A-minus-C comparison only from unique matched successful rows with valid C provenance and finite metrics. Raw row counts remain visible. Failed rows count as terminal coverage, not successful experiments. Component results are reported separately and never fill protocol cells.

```bash
.venv/bin/python -m pytest -q tests/test_grouped_heart.py tests/test_evidence_report.py tests/test_master_audit.py
PYTHONPATH=. .venv/bin/python scripts/evidence_report.py --output docs/evidence_status.md
PYTHONPATH=. .venv/bin/python scripts/paper_protocol_report.py --allow-partial
PYTHONPATH=. .venv/bin/python scripts/master_audit.py
```

The audit now includes component attempt markers even when no component result CSV exists, and reports malformed markers instead of treating them as successful or deleting them. Existing report-number verification remains strict about the legacy duplicate ledger and incomplete grid. [Current evidence status](evidence_status.md) contains ledger-derived counts and pending comparisons; it is not a completion claim.

Follow-up verification: 88 tests passed; targeted Ruff checks passed. The report-number verifier still checks 143 existing values and reports the preserved 68 duplicate legacy clean_v1 run-key rows and incomplete legacy grid. No benchmark ledger or saved production model was rewritten.
