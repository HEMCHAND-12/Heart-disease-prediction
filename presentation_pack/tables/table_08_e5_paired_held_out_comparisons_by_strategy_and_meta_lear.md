**Table 8. E5 paired held-out comparisons by strategy and meta-learner.**

| Strategy / meta-learner | Test precision | Test recall | Test F1 | McNemar p | DeLong p | Verdict vs. baseline |
|---|---:|---:|---:|---|
| Class weight / LogitBoost-style | 94.42% | 66.65% | 78.14% | 1.57e-38 | 3.29e-35 | Mixed: higher precision/F1 and ranking, lower recall |
| Class weight / Logistic regression | 83.84% | 72.94% | 78.01% | 1.10e-19 | 4.32e-35 | Better on measured accuracy, precision, recall, F1 and ranking; significant paired differences |
| ROS / LogitBoost-style | 94.70% | 66.24% | 77.95% | 9.60e-40 | 6.49e-37 | Mixed: higher precision/F1 and ranking, lower recall |
| ROS / Logistic regression | 83.48% | 72.82% | 77.79% | 1.13e-19 | 7.45e-35 | Better on measured accuracy, precision, recall, F1 and ranking; significant paired differences |
| SMOTE / LogitBoost-style | 97.66% | 66.35% | 79.02% | 1.37e-45 | 3.06e-17 | Mixed: higher precision/F1, lower recall; ROC-AUC/PR-AUC lower than baseline |
| SMOTE / Logistic regression | 90.55% | 69.35% | 78.55% | 9.71e-33 | 2.31e-18 | Mixed: higher F1 and PR-AUC, lower recall and ROC-AUC |

Source: `docs/final_report.md`; underlying sources named in report.
