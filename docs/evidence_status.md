## Ledger evidence and protocol coverage

Coverage counts logical configurations, not raw rows or operating thresholds. The two protocol grids are separate. Duplicate configurations remain visible and prevent completion certification.

| Grid | Raw rows | Terminal cells | Expected | Missing | Duplicate configurations | Duplicate keys | Unexpected cells | Terminal coverage complete |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| legacy | 59 | 59 | 1152 | 1093 | 0 | 0 | 0 | no |
| audited_v2 | 59 | 59 | 1152 | 1093 | 0 | 0 | 0 | no |

### Prespecified PaRSEL + ROS + LDA comparisons

**paper protocol - not a valid generalisation estimate** applies to A. Gaps are A minus C on the same track and seed, never a comparison of test-selected maxima.

| Track | Seed | Status | Accuracy gap A−C | ROC-AUC gap A−C | Evidence |
|---|---:|---|---:|---:|---|
| diabetes | 42 | pending | — | — | missing matched A/C cells |
| diabetes | 0 | pending | — | — | missing matched A/C cells |
| diabetes | 1 | pending | — | — | missing matched A/C cells |
| diabetes | 2 | pending | — | — | missing matched A/C cells |
| heart | 42 | pending | — | — | missing matched A/C cells |

### Component evaluation ledger

Recorded rows: 12. Status counts: {'ok': 12}.
Duplicate component run keys: 0. No component is selected by test performance.
