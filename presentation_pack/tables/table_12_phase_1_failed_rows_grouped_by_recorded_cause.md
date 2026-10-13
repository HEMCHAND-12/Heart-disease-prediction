**Table 12. Phase 1 failed rows grouped by recorded cause.**

| Failure cause | Rows | Handling |
|---|---:|---|
| RFE empty-validation bug (`shape=(0, 6)`) | 18 | Preserved as failed; corrected reruns use v3 keys |
| Specialized sampler unavailable (`smote-variants` import failure) | 30 | Marked unavailable; no substitute used |
| Interrupted Factor Analysis PaRSEL stack | 1 | Timed out without checkpoint; no result inferred |

Source: `docs/final_report.md`; underlying sources named in report.
