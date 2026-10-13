**Table 9. E2 frozen threshold operating points on the held-out diabetes test set.**

| Operating point | Frozen threshold | Precision | Recall | F1 | Specificity | Balanced accuracy | Confusion matrix [TN, FP, FN, TP] |
|---|---:|---:|---:|---:|---:|---:|---|
| Default baseline | 0.500000 | 74.72% | 70.06% | 72.31% | 97.80% | 83.93% | [17,898, 403, 509, 1,191] |
| Validation max-F1 | 0.613937 | 76.46% | 68.76% | 72.41% | 98.03% | 83.40% | [17,941, 360, 531, 1,169] |
| Validation recall >= 0.90 | 0.081557 | 46.49% | 88.88% | 61.05% | 90.50% | 89.69% | [16,562, 1,739, 189, 1,511] |

Source: `docs/final_report.md`; underlying sources named in report.
