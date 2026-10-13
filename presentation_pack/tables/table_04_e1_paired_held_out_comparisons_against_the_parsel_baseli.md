**Table 4. E1 paired held-out comparisons against the PaRSEL baseline.**

| Alternative | McNemar p | DeLong p | Verdict |
|---|---:|---:|---|
| PAC | 1.27e-200 | 0.00666 | Mixed: PaRSEL has better accuracy/F1/ranking, PAC has higher recall; no universal improvement claim |
| Ridge | 6.31e-188 | 0.00864 | Mixed: PaRSEL has better accuracy/F1/ranking, Ridge has higher recall; no universal improvement claim |
| SGD | 5.27e-321 | 2.42e-27 | Mixed: PaRSEL has better accuracy/F1/ranking, SGD has higher recall; no universal improvement claim |
| XGBoost | 1.44e-99 | 3.03e-44 | Mixed: PaRSEL has better accuracy/F1/PR-AUC, XGBoost has higher recall and ROC-AUC; no universal improvement claim |
| Logistic regression | 9.49e-181 | 0.02598 | Mixed: PaRSEL has better accuracy/F1/PR-AUC, logistic regression has higher recall; no universal improvement claim |

Source: `docs/final_report.md`; underlying sources named in report.
