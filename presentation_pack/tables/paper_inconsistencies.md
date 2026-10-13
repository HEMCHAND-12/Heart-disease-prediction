# Paper inconsistencies for presentation

| Paper issue | Observation | Evidence / source |
| --- | --- | --- |
| Base-model metrics | Some reported F1 values do not reconcile with the associated precision and recall. | results/comparison_to_paper.md; docs/final_report.md |
| PaRSEL across balancers | Several PaRSEL rows are near-identical across balancing methods despite different sampling procedures. | results/comparison_to_paper.md; docs/decisions.md |
| Factor Analysis rows | Some reported FA outputs behave like constant predictions, so accuracy near chance needs to be read with class balance and other metrics. | docs/final_report.md Table 13; results/phase1_fa_predictions.csv |
| ROS + RFE, PAC | The paper reports about 49% accuracy together with about 90% F1, which is an internal metric inconsistency. | User-provided task; results/comparison_to_paper.md |

These are flagged for discussion, not corrected by inventing replacement values. The row-level source tables are rasterized in the supplied paper and not reliably extractable here.
