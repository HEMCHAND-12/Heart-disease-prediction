**Table 21. Heart Table 12 values and closest measured comparisons.**

| Configuration | Accuracy | Precision | Recall | F1 | Verdict |
|---|---:|---:|---:|---|
| Noor et al. Table 12: ProWRAS + LDA | 98% | 94% | 97% | 95% | Not comparable: ProWRAS is unavailable here, and the source contains 70,000 rather than approximately 50,000 rows. |
| Closest available: PaRSEL + LDA, samplers skipped as no-ops | 71.52% | 72.57% | 69.14% | 70.81% | Not reproduced numerically; this is not the ProWRAS configuration. |
| Final selected surrogate + RFE, max-F1 threshold | 70.53% | 67.08% | 80.57% | 73.21% | Not a configuration-matched comparison. |

Source: `docs/final_report.md`; underlying sources named in report.
