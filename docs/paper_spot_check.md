# Source-table and export spot check

The local source PDF is `Heart_Disease_Prediction_Using_Stacking_Model_With_Balancing_Techniques_and_Dimensionality_Reduction.pdf`, SHA-256 `3ea06a32d4b509d1cca711b6075afb7b02e751152baf7f8599aa538aeeb7b565`. Pages below are one-based PDF pages. These rows were visually checked against rendered source pages and the catalog used to generate the comparison tables. This is a spot check, not certification of every transcribed cell.

| Source table / row | PDF page | Accuracy / F1 / precision / recall (%) | Printed time | Catalog check |
|---|---:|---|---|---|
| Table 3, PaRSEL, no reduction | 12 | 97 / 80 / 93 / 70 | 1 min 3 sec | Matches |
| Table 9, PAC, RFE | 15 | 87 / 88 / 38 / 87 | 27 min | Matches; unusual time retained |
| Table 11, LogitBoost, no reduction | 16 | 91 / 92 / 50 / 90 | 49 se3c | Matches; printed typo retained |
| Table 12, PaRSEL, LDA | 16 | 98 / 95 / 94 / 97 | 10 sec | Matches |

The generated report, Word file and slide deck include the current heart interpretation. The component ledger records unchanged class counts for the heart ProWRAS/LoRAS configurations. Those rows establish no sampling benefit. No eligible saved heart result reached 95% or 98% accuracy.

All ten comparison tables retain missing cells as `not run`. Original-author implementation equivalence and unreviewed source cells remain unverified. The paper's averaging convention is not established; our comparison reports binary F1 explicitly.
