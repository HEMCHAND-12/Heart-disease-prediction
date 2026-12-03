# Baseline audit — 2026-12-03

Read-only Phase 0 audit, before implementation changes.

- Branch: `data/paper-balanced-training`; 18 commits ahead of upstream.
- Pre-existing changes: `results/config.json`, `results/heart_clean_v2.csv` modified; untracked root CSV copies, `majorproject.zip`, `new/`, presentation archive and `results/paper_protocol_replication.csv`. These are user state, not newly generated work.
- `make status`: no experiment workers. Its E1 percentage exceeds 100% and is not a valid completion measure.
- `pytest -q`: 37 passed, four warnings, 9.58 seconds.
- Report verifier: 143 values checked; fails for 68 duplicate legacy clean_v1 run-key rows and incomplete paper protocol (58/1,152).

| Ledger | Rows | Recorded status counts |
|---|---:|---|
| all_runs | 142 | ok 93; failed 49 |
| extension_results | 252 | ok 251; planned 1 |
| heart_experiments | 121 | ok 86; failed 4; unavailable 18; superseded 12; started 1 |
| heart_clean_v2 | 11 | started 4; ok 6; interrupted 1 |
| paper_protocol_replication | 58 | ok 58 |

Counts describe ledger rows, not independent fits. Two operating-point rows can describe the same fit; started markers are not failures or completed scores. Failure text must be inspected to distinguish timeouts.

## clean_v2 coverage

raw_raw: XGBoost/none, surrogate/RFE, PaRSEL/LDA have two recorded threshold rows each. The surrogate has an interrupted record followed by scored rows under the same version; retain this provenance anomaly. PaRSEL/RFE has a started marker with no terminal result and is blocked under that version. All four clean_clean and all four clean_rawtest configurations have no attempt rows.

## Protocol discrepancy

Existing protocol A is random row split/train-only reduction; B is group split/full-data reduction; C is random row split/full-data reduction. These are not the A literal / B train-only random / C fully group-safe meanings requested in the master task. Existing keys and meanings must remain immutable. A corrected grid needs explicit new protocol keys and cannot be represented as completion of the legacy grid.
