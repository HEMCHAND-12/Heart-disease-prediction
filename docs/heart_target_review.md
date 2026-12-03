# Heart target review — evidence read on 2026-12-03

This is a preliminary review, not the completed Phase 6 matched-grid analysis. No model was selected or tuned using test scores in this review. Values below are read directly from existing ledgers, including newly appended cleaning results.

| Configuration / exact run key | Accuracy | ROC-AUC | Scope |
|---|---:|---:|---|
| `HEART:CLEAN:raw_raw:XGBoost:none:max_f1:clean_v2` | 0.715734590386401 | 0.8019878596885586 | Group-safe raw outer and validation splits; standalone model |
| `HEART:CLEAN:clean_clean:XGBoost:none:max_f1:clean_v2` | 0.7162506367804381 | 0.8009457650709573 | Group-safe cleaned outer and validation splits; standalone model; new result in this run |
| `HEART:CLEAN:clean_clean:LogitBoost_surrogate:RFE:max_f1:clean_v2` | 0.706353249399607 | 0.7931554452937573 | Group-safe outer and validation splits; new result in this run |
| `HEART:FINAL_TEST:max_f1:LogitBoost_surrogate:RFE:seed42` | 0.7052857142857143 | 0.7878264919433444 | Previously saved demo model; historical heart split, not the new group-safe cleaning protocol |

The paper's 98% heart accuracy and the requested >95% target are **not reached by these group-safe results**. The largest observed accuracy among the listed group-safe evaluations is 71.6251%; the largest listed AUC is 0.80199. These are observed results under specific configurations and thresholds, not a theoretical performance ceiling or permission to select a model on the test set. The cleaned test population differs from the raw population, so its score difference cannot be attributed solely to improved training.

The complete eight-balancer grid, true LogitBoost and training-only tuning have not been evaluated. Full matched corrected A-versus-C paper-protocol comparisons are not available. Consequently this review cannot establish the final best result under every requested technique or quantify the protocol gap. Existing legacy protocol labels do not match the master-task labels; see `docs/RUNBOOK.md`. No leaky result is used to support a headline or target claim.

The main diabetes model's frozen default point is 0.9694515274236288 accuracy and 0.9709521176920578 ROC-AUC, exact key `FINAL:test:max_f1:SMOTE:LogitBoost_style` in `results/extension_results.csv`. Its precision/recall trade-off remains as documented in the report; it does not imply comparable heart performance.

A bounded corrected A checkpoint produced accuracy 0.7248571428571429 and ROC-AUC 0.7916556564589899 at key `paper_protocol:heart:A_literal_reduce_first:seed42:SMOTE:none:PaRSEL:v2`. It has five held-out predictor rows overlapping training. With reducer `none` there is no fitted reduction to leak; duplicate overlap still makes it **paper protocol - not a valid generalisation estimate**. This is not a matched comparison with the final RFE surrogate or an estimate of the requested A-versus-C gap.
