**Table 15. Final diabetes model held-out metrics at both frozen thresholds.**

| Operating point | Threshold | Accuracy | Precision | Recall | F1 | Specificity | Balanced accuracy | ROC-AUC | PR-AUC | Brier | Confusion [TN, FP, FN, TP] |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| Final max-F1 (default) | 0.586495 | 0.969452 | 0.968992 | 0.661765 | 0.786438 | 0.998033 | 0.829899 | 0.970952 | 0.856374 | 0.025486 | [18,265, 36, 575, 1,125] |
| Final validation recall >= 0.90 | 0.108906 | 0.915154 | 0.500507 | 0.870588 | 0.635602 | 0.919294 | 0.894941 | 0.970952 | 0.856374 | 0.025486 | [16,824, 1,477, 220, 1,480] |

Source: `docs/final_report.md`; underlying sources named in report.
