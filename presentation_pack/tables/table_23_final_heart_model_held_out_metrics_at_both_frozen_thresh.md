**Table 23. Final heart model held-out metrics at both frozen thresholds.**

| Operating point | Threshold | Accuracy | Precision | Recall | F1 | Specificity | Balanced accuracy | ROC-AUC | PR-AUC | Brier | Confusion [TN, FP, FN, TP] |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| Final max-F1 (default) | 0.369733 | 0.705286 | 0.670752 | 0.805746 | 0.732078 | 0.604940 | 0.705343 | 0.787826 | 0.767932 | 0.186716 | [4,237, 2,767, 1,359, 5,637] |
| Final validation recall >= 0.90 | 0.258559 | 0.652500 | 0.601874 | 0.899800 | 0.721283 | 0.405483 | 0.652641 | 0.787826 | 0.767932 | 0.186716 | [2,840, 4,164, 701, 6,295] |

Source: `docs/final_report.md`; underlying sources named in report.
