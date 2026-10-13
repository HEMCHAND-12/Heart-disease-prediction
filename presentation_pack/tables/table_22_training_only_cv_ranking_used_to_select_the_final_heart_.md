**Table 22. Training-only CV ranking used to select the final heart model.**

| Model | Reducer | Mean CV F1 | Fold SD |
|---|---|---:|---:|
| XGBoost | RFE | 0.7243 | 0.0062 |
| XGBoost | LDA | 0.7230 | 0.0054 |
| XGBoost | none | 0.7222 | 0.0070 |
| PaRSEL | RFE | 0.7200 | 0.0041 |
| LogitBoost_surrogate | RFE | 0.7192 | 0.0063 |
| PaRSEL | none | 0.7177 | 0.0043 |
| LogitBoost-style surrogate | none | 0.7172 | 0.0061 |
| LogitBoost-style surrogate | LDA | 0.7171 | 0.0054 |
| Ridge | LDA | 0.7080 | 0.0039 |
| Ridge | none | 0.7080 | 0.0040 |
| Ridge | RFE | 0.7079 | 0.0051 |
| PAC | LDA | 0.7016 | 0.0042 |
| PaRSEL | LDA | 0.7013 | 0.0284 |
| PAC | none | 0.6987 | 0.0046 |
| PAC | RFE | 0.6970 | 0.0040 |
| SGD | LDA | 0.6413 | 0.1681 |
| SGD | none | 0.6367 | 0.0141 |
| SGD | RFE | 0.6327 | 0.0339 |

Source: `docs/final_report.md`; underlying sources named in report.
