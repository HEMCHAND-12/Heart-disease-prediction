# Ordered terminal queue — execution update 2026-12-07

## Current priority and exact resume

The remaining priority is **J6, J4, J8, J5, J7**, with J9 conditional on native external data and provenance. J2/J3 are complete. J6 comes first because it tests the prespecified matched protocol comparison; no model settings or training-only search space changed. No overnight jobs are launched from this environment.

The detached setsid/nohup fallback received an interruption at **2026-12-07 10:02:49 Asia/Kolkata** when the agent turn was interrupted. Its fitting child was killed and the queue lock released. tmux was unavailable. The runner therefore did not survive this interruption, so the master's persistence stop condition applies: **no further production experiments will be launched from this environment**. The host/window-closing survival guarantee is unverified. This is an interrupted attempt, not a failed or timeout ledger row. J2 and J3 are complete; J4 has two successful diabetes stacks, seven cells not run, and one interrupted combined-stack cell blocked by its original marker.

Run this in **your own terminal**, after checking no queue/master is alive:

```bash
sudo apt install tmux  # only if missing; run from your own terminal
cd ~/"Major project" && source .venv/bin/activate
git push mine HEAD:major-project-parsel-extension
tmux new -s run
PYTHONPATH=. python -m scripts.run_queue --list
PYTHONPATH=. python -m scripts.run_queue --run --only J6 --stop-on-error
PYTHONPATH=. python -m scripts.execute_master --boundary-only J6
PYTHONPATH=. python -m scripts.run_queue --run --only J4 --stop-on-error
PYTHONPATH=. python -m scripts.execute_master --boundary-only J4
PYTHONPATH=. python -m scripts.run_queue --run --only J8 --stop-on-error
PYTHONPATH=. python -m scripts.execute_master --boundary-only J8
# detach: Ctrl+B then D; reattach: tmux attach -t run
# check: make queue-status
```

If tmux is not installed, install it from your terminal (`sudo apt install tmux`) before starting. The default J4 command **skips the blocked combined stack** and runs the other pending cells. Its exit 2 reports incompleteness; execute the following commands on separate lines as shown. After tonight's J6/J4/J8 sequence, `python -m scripts.execute_master --from-job J5` runs J5, J7, then conditional J9. A single-command equivalent for tonight is `PYTHONPATH=. python -m scripts.execute_master --from-job J6 --until-job J8`; it performs the boundary audits, exports and local commits automatically. The J7 wall cap is 24 hours, with diabetes first. J9 remains blocked without both native `data/pima.csv` and its matching provenance JSON. No Pima input was downloaded or adapted.

The interrupted cell's existing key is:

`COMPONENT:diabetes:f233fc470e904201f35310d061cb46ca0a6bc7ca5c3e428b769fb4f87f69929b:PaRSEL:ROS:none:LogitBoost_surrogate:PAC,Ridge,SGD,XGBoost,LightGBM,CatBoost:seed42:components_v1`

Only after reviewing that attempt and confirming recovery is appropriate, use a fresh version; existing terminal successes/failures will still be skipped:

```bash
PYTHONPATH=. python -m scripts.run_queue --dry-run --only J4 --retry-version recovery_20261207a
PYTHONPATH=. python -m scripts.run_queue --run --only J4 --retry-version recovery_20261207a --stop-on-error
PYTHONPATH=. python -m scripts.execute_master --boundary-only J4
```

The environment did not perform this recovery. No terminal score for that interrupted cell can be verified. Keep the original marker and all ledger rows.

## Authorised master execution

Production execution began on 2026-12-07 using the explicitly authorised `setsid`/`nohup` fallback because tmux is unavailable. See `logs/queue_run.log`, `logs/master_run.log`, `logs/master_state.json`, and generated [FINAL_STATUS.md](FINAL_STATUS.md). Only start the commands below when `make queue-status` and the master PID/lock show no live runner. The master never pushes; the explicit user-requested backup command above pushes the current branch to `mine/major-project-parsel-extension`.

The master defaults to **J6, J4, J8, J5, J7, J9**. Completed J2/J3 remain independently selectable. Each job uses the same queue lock, markers and native ledgers. A failed cell ends that job; the master records and audits it, commits locally, then moves to the next job without retrying. Three consecutive unsuccessful jobs stop launching. J9 is skipped as blocked without native Pima/provenance. J7 enumerates diabetes before heart and stops before claiming a cell if the cell's full hard cap would exceed its 86,400-second wall budget. Remaining cells are not run, not failed or invented results.

```bash
cd ~/"Major project" && source .venv/bin/activate
PYTHONPATH=. python -m scripts.run_queue --list
make queue-status
# tmux, if installed:
tmux new -s run
PYTHONPATH=. python -m scripts.execute_master
# detach: Ctrl+B then D; reattach: tmux attach -t run

# Fallback when tmux is unavailable (one master only):
mkdir -p logs
setsid nohup .venv/bin/python -u -m scripts.execute_master >> logs/master_run.log 2>&1 < /dev/null &
# inspect without launching another process:
cat logs/master_state.json
tail -n 20 logs/master_run.log
make queue-status

# Resume at the first incomplete job; terminal and blocking evidence are reused:
PYTHONPATH=. python -m scripts.execute_master --from-job J6
# Independent bounded grid command, only if no master/queue is running:
PYTHONPATH=. python -m scripts.run_queue --run --only J7 --track diabetes --max-wall-seconds 86400 --stop-on-error
```

`--until-job J8` limits the master to tonight's J6/J4/J8 sequence. The queue's `--until` filters job numbers rather than the priority prefix: `--until J8` would also select J7, so use explicit `--only` or the master for this order. Never erase markers. A prior marker without a terminal row requires review and an explicit new recovery version; the master never invents one.

At each job boundary the master regenerates comparisons/reports, runs pytest, ruff, the append-only/duplicate audit and the report verifier, exports Word/PDF and all slides, prints modified/staged files, and commits locally. The only accepted verifier flags are the recorded 68 clean_v1 duplicate rows and the incomplete 59/1,152 legacy protocol grid. Any new verifier failure stops execution.

```bash
python -m pip install -r requirements-export.txt
PYTHONPATH=. python -m scripts.paper_comparison --refresh
PYTHONPATH=. python -m scripts.final_status
PYTHONPATH=. python -m scripts.final_status --check
PYTHONPATH=. python -m scripts.export_deliverables
```

Exports: `docs/export/final_report.docx`, `docs/export/final_report.pdf`, `presentation_pack/slides/presentation.pdf`, and report copies under `presentation_pack/report/`. `docs/export/manifest.json` hashes the exported sources/artifacts. Chrome/Chromium must be installed locally for PDF export. Word uses python-docx; Markdown-to-HTML uses mistune. These are optional export dependencies pinned separately from the experiment environment. The slide PDF prints all sections, not only the currently active HTML slide.

Use this queue instead of launching the old whole-grid commands. The original code-and-test development launched no production queue or calibration; the later production execution and its persistence stop are recorded above. The only fitted smoke uses a tiny synthetic dataset and a scratch ledger outside the project. Current ordered status is saved in [queue_plan.txt](queue_plan.txt); regenerate it with `--list` because it is a snapshot.

## User terminal commands

Install tmux locally if needed (`sudo apt install tmux`); this environment could not authenticate sudo. Then:

```bash
tmux new -s run
cd ~/"Major project" && source .venv/bin/activate
PYTHONPATH=. python -m scripts.run_queue --list
PYTHONPATH=. python -m scripts.run_queue --dry-run --only J6
PYTHONPATH=. python -m scripts.run_queue --run --only J6 --stop-on-error
```

Detach: **Ctrl+B then D**. Reattach: `tmux attach -t run`. Check from a second terminal: `make queue-status`.

Nohup alternative, run only in your own terminal:

```bash
cd ~/"Major project"
mkdir -p logs
nohup env PYTHONPATH=. .venv/bin/python -m scripts.execute_master --from-job J6 --until-job J8 > logs/queue_console.log 2>&1 < /dev/null &
```

Neither tmux nor nohup makes a process survive a reboot. They preserve it across terminal closure; after a reboot, rerun the queue. The durable ledger/marker state determines what can resume safely.

## Ordered jobs and dependencies

| Job | Scope | Current distinct work | Remaining ETA | Dependencies |
|---|---|---|---|---|
| J1 | Audit all A/B/C cleaning populations × four existing model/reducer combinations | All 12 configurations already terminal; no six remaining | 0 seconds of fitting | None |
| J2 | ProWRAS/LoRAS re-implementations + LDA; PaRSEL and XGBoost; diabetes then heart, seed 42 | 8 complete | 0 seconds remaining | None |
| J3 | ProWRAS re-implementation/LDA stack, true LogitBoost vs surrogate; both tracks | All 4 complete; 2 new true-meta cells plus 2 reused surrogate rows | 0 seconds remaining | J2 supplies the shared comparator |
| J6 | Fixed PaRSEL + ROS + LDA, corrected A literal vs C leakage-free; diabetes seeds 42/0/1/2, heart seed 42 | 10 cells, one already terminal and nine pending | Unknown for missing cells | Matched cells required before claiming a gap |
| J4 | Each of LightGBM/CatBoost added separately to the base layer, both added together, and each standalone; both tracks | 2 successful; 7 not run; 1 interrupted marker blocked | Unknown for remaining cells | None; fixed surrogate for base-layer comparisons |
| J8 | Frozen grouped training-CV search, both tracks | Two runnable searches; per-fold checkpoints | Unknown | Committed frozen config and training data; no test-ledger rankings |
| J5 | MWMOTE/RWOS package implementations × LDA/RFE × PAC/Ridge/SGD/XGBoost/PaRSEL; diabetes then heart | 40 pending | Unknown | None |
| J7 | 8 balancers × none/RFE/LDA/FA × five paper models; diabetes then heart | 320 cells: 8 terminal from J2; 312 not run, including 40 shared with pending J5 | Unknown | J2/J5 shared cells execute earlier in the full queue |
| J9 | Separate diabetes_shared_features_v1 external experiment | Implemented; blocked only until native Pima/provenance are supplied | Unknown | Native external data and provenance; never the final eight-feature model |

These are counts from the queue plan and existing ledgers, not performance results. J1's historical stack rows retain their OOF limitations; completion does not retroactively certify them. J8 is now implemented with the frozen candidate bank and grouped nested training-CV workflow described below. J9 now names the separate three-feature experiment; it never loads the final eight-feature model. Native Pima data and its provenance are still missing, so no external result is claimed. See `docs/tuning_and_external_protocols.md` for the frozen designs and measurement warning.

Dependencies describe ordering/shared comparisons. `--only JOB` deliberately permits an independently runnable job without launching its predecessors. A shared comparator is reused once, not refitted. A terminal failure is also skipped; it is not a successful comparison. Status prints the native ledger success/failure counts. J8 is runnable independently of J7 because its candidate bank is frozen. J9 becomes runnable only when its required native data and provenance checks pass.

## Inspection and bounded selection

```bash
PYTHONPATH=. python -m scripts.run_queue --list
PYTHONPATH=. python -m scripts.run_queue --dry-run
PYTHONPATH=. python -m scripts.run_queue --status
PYTHONPATH=. python -m scripts.run_queue --run --only J6 --stop-on-error
PYTHONPATH=. python -m scripts.run_queue --run --only J6 --stop-on-error
make queue-list
make queue-status
make queue QUEUE_ARGS='--only J6 --stop-on-error'
```

`--only 6` and `--until 3` are accepted aliases for J6/J3. J6 runs only the ten prespecified cells, never the 1,152-cell grids. J7 is the 320-cell component grid, not a request to finish the legacy protocol grids. Dry-run prints each exact configuration, native run key, ledger, fit cap, state, timing evidence and the applicable job command. Shared cells are labelled and excluded from the remaining ETA. Listing/status/dry-run load no model or dataset into an estimator and create no result or lock files.

## Timing and calibration

Existing successful matching configurations' recorded `fit_seconds` supply estimates; J1 uses one max-F1 row per fit, not both operating-point rows. Missing method-specific timings remain **unknown** rather than borrowing unrelated sampler or learner timings. The total ETA is unknown while any executable unique pending cell is untimed. Known subtotals are displayed separately; blocked jobs are excluded, not counted as completed. The historical timing table below is context, not a promised ETA for new methods.

Optional calibration, **not executed during queue development**:

```bash
PYTHONPATH=. python -m scripts.run_queue --calibrate J2
```

This times the first cell in that job with a **120-second hard cap**, using an inner grouped holdout drawn entirely from the original training partition. The original project test rows never reach that fit. It writes a timing-only row to `results/queue_calibration.csv` and separate calibration markers, consuming no production attempt marker. The measured training-only time is labelled a proxy, not full-row runtime or a benchmark score. A timeout is retained as failed calibration and does not become an ETA. Calibration uses the queue lock. It is not supported for J1 (existing timings) or unimplemented jobs.

## Durability, cancellation and restarts

- One terminal result row per newly executed configuration. Component and J6 cells append to the existing native ledgers and use their existing marker directories/keys. New hypothetical J1 remainder scores use `results/queue_results.csv` with both frozen operating points nested in one row; original clean_v2 rows are never edited. Today all J1 cells are already scored, so this path is skipped.
- Durable pre-fit markers are exclusively created and fsynced before any fitting. Any terminal native ledger row, successful or failed, is skipped across versions. A marker without a terminal row is blocked. Malformed markers block execution for inspection; they are never silently erased. Native commands and the queue must not run concurrently against the same ledgers.
- Whole-cell killable child limits are **600 seconds for standalone** and **1,800 seconds for the stack**, including preparation and scoring inside that child. For a hypothetical cleaning remainder, that whole-cell cap covers validation plus final training. Timeouts and reasons are recorded. Every threshold is frozen on training-side validation; test scores are never used to tune/select.
- `logs/queue_YYYY-MM-DD.log` records starts, terminal outcomes, skips and interrupts, with worker output in the same file. Dates use Asia/Kolkata. The exclusive `logs/queue.lock` uses an advisory OS lock plus PID/start-token checks. Normal exits release it; stale dead-process ownership is recovered automatically. A second live queue is refused.
- Ctrl+C/SIGTERM stops the fitting child and leaves its marker blocked. Linux parent-death signalling also kills the fitting child if the queue parent is SIGKILLed. SIGKILL cannot log a final line, but the marker survives. No retry loop is used. Signal behavior on non-Linux systems is not certified; this runner uses Linux `/proc`, fork and flock.
- Resume with the same command to skip completed/blocked cells and continue other work. For an explicitly reviewed interrupted cell/job with no terminal row, use a fresh version, for example:

```bash
PYTHONPATH=. python -m scripts.run_queue --dry-run --only J2 --retry-version recovery_20261205b
PYTHONPATH=. python -m scripts.run_queue --run --only J2 --retry-version recovery_20261205b --stop-on-error
```

`--retry-version` requires one selected job, preserves every old marker and still skips every terminal configuration. Reusing the recovery key stays blocked. `--stop-on-error` stops at a newly recorded failed fit; existing markers are skipped and reported. Exit codes: 0 selected work terminal without new failures/blocks, 1 stop-on-error fit failure, 2 blocked/incomplete or refused queue, 130 interrupted. Terminal coverage is not all-success certification.

J6 A rows stay in the separate protocol ledger with the label **paper protocol - not a valid generalisation estimate**. Corrected C uses grouped outer/OOF partitions and fold-local fitting. ProWRAS/LoRAS names and marker/row provenance explicitly say **re-implementation, not reference code**. Heart near-balanced sampling is a recorded no-op, not evidence of a balancing improvement. No accuracy target is used.

## Local validation and scratch smoke

```bash
PYTHONPATH=. python -m scripts.run_queue --smoke --scratch-dir /tmp/parsel-queue-smoke
python -m pytest -q tests/test_run_queue.py tests/test_hard_timeout.py
```

Smoke uses 80 synthetic rows, LDA, ROS and the small true LogitBoost estimator, with a 20-second child cap. It refuses scratch paths inside the project, labels its scratch CSV `synthetic_smoke_not_project_results`, and never touches production ledgers. The development smoke completed in 2.351 seconds as recorded in `/tmp/parsel-queue-smoke-20261205/smoke.csv`. That duration is smoke evidence, not a project-row ETA. Validation: 106 tests passed; Ruff passed; the existing report verifier retains its two known legacy/incompleteness errors. Tests cover completed/failed skips, marker blocking, locks, resume after SIGKILL, parent-death child cleanup, no-fit dry-run and calibration training isolation.

No full project queue, calibration, tuned search, Pima validation, or tmux/nohup deployment was executed here. The existing report-number verifier still reports the preserved legacy duplicate rows and incomplete legacy protocol grid. The documentation below retains historical component commands/timing context; prefer the queue for ordered execution.

---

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

The existing complete-grid report renderer and verifier still expect the legacy grid; full corrected-grid and component-grid report integration is unfinished. `--allow-partial` publishes explicit incompleteness without waiving verifier checks. Training-CV tuning and separate E8 shared-feature runners are implemented; their project evaluations remain not run. Saved heart-pipeline cleaning/deployment and final packaging still need appropriate evaluated artifacts. No new model performance is claimed by this code-and-test checkpoint.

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

## J8/J9 and generated reporting follow-up

See [tuning_and_external_protocols.md](tuning_and_external_protocols.md) for the frozen search space/budget, checkpoint/recovery rules and the separate external model. No production evaluation was launched for this change. J8 has per-CV-fit/final-fit timeouts rather than a single timeout for its entire search. Interrupted CV checkpoints are recovered only with an explicit new version; terminal folds and final rows are never silently retested.

```bash
PYTHONPATH=. python -m scripts.run_queue --list
PYTHONPATH=. python -m scripts.run_queue --dry-run --only J8
# Execute later in the user's terminal only:
PYTHONPATH=. python -m scripts.run_queue --run --only J8 --stop-on-error
PYTHONPATH=. python -m scripts.run_queue --dry-run --only J9
PYTHONPATH=. python -m scripts.paper_comparison --refresh
python -m scripts.export_word --source docs/final_report.md --output docs/export/final_report.docx
```

Word export currently requires the missing optional `python-docx` package. Install it locally with `python -m pip install python-docx`. No actual Word output or layout is claimed until that succeeds. The paper comparison refresh reads partial ledgers, generates Tables 3–12 with missing cells shown as `not run`, updates the report/heart review/HTML deck and keeps historical/protocol variants separate. Queue completion/interruption attempts this refresh without reclassifying a packaging failure as a reason to retest models. PDF snapshots are historical and are not regenerated by the HTML/Markdown refresh.
