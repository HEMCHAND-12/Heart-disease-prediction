# Master-task runbook

Run from `/home/hemchand/Major project` in a persistent terminal. No commands push commits. Keep the original datasets and all existing ledger rows unchanged. Do not launch two writers against the same ledger.

## Audit and checks

```bash
make status
PYTHONPATH=. .venv/bin/python scripts/master_audit.py
.venv/bin/python -m pytest -q
PYTHONPATH=. .venv/bin/python scripts/verify_report_numbers.py
```

Tests took 10–40 seconds in this session. The verifier currently fails for 68 duplicate legacy clean_v1 run-key rows and incomplete protocol grids. Do not delete duplicate rows to make it green. A documented canonical view and corresponding verifier update need separate review; the raw evidence remains immutable.

## Phase 1 cleaning queue

```bash
PYTHONPATH=. .venv/bin/python scripts/heart_clean_v2.py --stack-timeout 1800
```

Existing attempt markers are skipped, including interrupted ones. Each standalone fit is bounded at 600 seconds; stack fits at 1,800 seconds. A configuration has validation and full-training fits, so upper bounds are 20 and 60 minutes respectively, plus data preparation. The full 12-configuration queue can take hours. Actual fit times vary widely; no reliable total ETA has been measured.

For the previously blocked raw PaRSEL/RFE configuration, this session submitted exactly one recovery version:

```bash
PYTHONPATH=. .venv/bin/python scripts/heart_clean_v2.py --version raw_raw --model PaRSEL --reducer RFE --run-version clean_v2_recovery_20261203 --stack-timeout 1800
```

If that key is interrupted, it remains blocked. Inspect the audit first. A genuinely interrupted unscored configuration needs a fresh explicit version such as `clean_v2_recovery_20261203b`; never erase its marker. New versions skip configurations with existing successful scores. Do not repeatedly retry a process that the execution host kills.

The heart stack currently uses ordinary stratified OOF partitions internally, even though the cleaning experiment's outer and validation partitions are group-safe. This is a remaining master-task deviation requiring a new, explicitly versioned group-safe stack before claiming every split meets the requested rule.

## Phase 1 protocol grids

The legacy 1,152-cell grid and corrected 1,152-cell grid are different experiments. Existing A/B/C labels must never be relabeled in-place.

Legacy grid resume (diagnostic only; duplicates and reduction leakage exist):

```bash
PYTHONPATH=. .venv/bin/python scripts/paper_protocol_replication.py both --protocol-set legacy --stack-timeout 1800
```

Corrected grid, the default for new runs:

```bash
PYTHONPATH=. .venv/bin/python scripts/paper_protocol_replication.py both --protocol-set audited_v2 --stack-timeout 1800
```

Corrected A is literal random split/full-data reduction; B is random split/train-only reduction; C is grouped split/fold-local reduction. Only C is intended as a valid generalisation estimate. Paper-protocol tables must say **paper protocol - not a valid generalisation estimate** for A/B. Corrected C groups OOF partitions and refits preprocessing/reduction/sampling inside the training fold.

Use `--limit 1` for one new row per selected track, or a larger positive limit for a checkpoint batch. Completed keys and durable pre-fit markers are skipped. `--run-version recovery_20261203b` permits a new key for an interrupted configuration, while skipping configurations with terminal rows. Never remove files under `results/paper_protocol_attempts/`. Each fit is capped at 600 seconds or 1,800 for the stack, recorded in its JSON marker. A full grid has 192 stack cells and 960 standalone cells: its timeout-only upper bound is 256 hours plus preparation; measured duration is unknown.

Publish explicitly partial coverage:

```bash
PYTHONPATH=. .venv/bin/python scripts/paper_protocol_report.py --allow-partial
```

The legacy complete-grid renderer without `--allow-partial` deliberately refuses incomplete coverage. A complete corrected-grid fixed-cell comparison and A/C gap renderer still needs implementation. The verifier must continue to report incompleteness until evidence exists; the partial report option does not waive checks.

## Phases 2–7: implementation still required

These are not runnable completed phases. Do not treat existing scripts as implementing the new master task.

- Phase 2: older pinned-version inspections; source-backed ProWRAS/LoRAS reimplementations and deterministic/count/isolation tests; reference checks for MWMOTE and RWO_sampling. Capability probe is in `docs/sampler_audit.md`. No new sampler installation was attempted.
- Phase 3: the new eight-balancer × four-reducer × five-model runner on both tracks is not implemented. Existing phase-1 scripts are not a substitute for this specification. Implement fold-local group-safe preprocessing/sampling and durable markers first, then provide a dedicated CLI. No honest terminal command exists yet for this missing runner.
- Phase 4: true LogitBoost and a prespecified group-safe training-CV search are not implemented in this session. The current LogitBoost-style estimator remains a surrogate. Do not rename it. Search budget and spaces must be frozen before scoring test data.
- Phase 5: E3 LightGBM/CatBoost and E8 external validation are not implemented. The Pima schema lacks HbA1c and differs from this model's inputs; downloading it does not make direct external validation valid. Source and schema review are required. New pinned packages must be installed only after a compatible version check. A deployable cleaning option is not yet added to the final saved heart pipeline.
- Phase 6: `docs/heart_target_review.md` reports the limited existing evidence; full matched protocol review awaits the grids. An observed score is not a theoretical ceiling.
- Phase 7: regenerate comparison tables, figures, report exports and slides only after those experiments. Current presentation artifacts describe earlier work and have not been refreshed for the master task. Existing app labels and checks were already present, not newly completed here.

For missing implementations, there is no truthful execution command yet. The commands above resume only the implemented Phase 1 work. No unimplemented phase is marked complete.
