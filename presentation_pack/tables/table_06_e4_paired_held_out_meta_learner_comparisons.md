**Table 6. E4 paired held-out meta-learner comparisons.**

| Meta-learner | McNemar p | DeLong p | Verdict vs. PaRSEL baseline |
|---|---:|---:|---|
| LogitBoost-style | 9.60e-40 | 6.49e-37 | Mixed: better accuracy, precision, F1, ROC-AUC and PR-AUC, but worse recall; no universal improvement claim |
| Logistic regression | 1.13e-19 | 7.45e-35 | Better on the measured held-out accuracy, precision, recall, F1, ROC-AUC and PR-AUC; both paired tests are significant |
| Weighted average | 0.330 | 0.457 | No significant difference by either paired test; no improvement claim |

Source: `docs/final_report.md`; underlying sources named in report.
