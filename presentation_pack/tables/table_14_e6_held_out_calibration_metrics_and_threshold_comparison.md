**Table 14. E6 held-out calibration metrics and threshold comparisons.**

| Calibration | Test Brier score | Max-F1 threshold / F1 | Recall-target threshold / recall / precision | Verdict vs. E2 |
|---|---:|---|---|---|
| E2 uncalibrated | 0.03889 | 0.61394 / 72.41% | 0.08156 / 88.88% / 46.49% | Reference |
| Platt | 0.03976 | 0.62368 / 72.41% | 0.02882 / 88.88% / 46.49% | No Brier improvement; selected predictions unchanged |
| Isotonic | 0.03749 | 0.44231 / 72.41% | 0.10897 / 89.24% / 45.60% | Brier improves by 0.00140; max-F1 predictions unchanged |

Source: `docs/final_report.md`; underlying sources named in report.
