# Heart target review — generated from ledgers

Regenerate with `python -m scripts.paper_comparison --refresh`. No test score is used to choose a model. Table 12's published values are claims, not optimisation targets. The source sizes, averaging conventions and implementations differ.

## Current Table 12 comparisons

Values: accuracy / F1 / precision / recall. Our F1 is binary; the paper's averaging conventions are not fully specified. Paper times are raw printed strings; our fit timers and hardware differ.

| Model | Reducer | Variant | Seed | Paper (%) | Ours (%) | Paper time | Our seconds | Status | Run key | Note |
|---|---|---|---:|---|---|---|---|---|---|---|
| PAC | LDA | grouped_components | 42 | 92% / 94% / 92% / 94% | not run | 15 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ; re-implementation, not reference code; source size differs; near-balanced sampling may be a no-op |
| Ridge | LDA | grouped_components | 42 | 79% / 86% / 53% / 60% | not run | 12 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ; re-implementation, not reference code; source size differs; near-balanced sampling may be a no-op |
| SGD | LDA | grouped_components | 42 | 81% / 88% / 97% / 81% | not run | 10 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ; re-implementation, not reference code; source size differs; near-balanced sampling may be a no-op |
| XGBoost | LDA | grouped_components | 42 | 79% / 86% / 52% / 59% | not run | 15 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ; re-implementation, not reference code; source size differs; near-balanced sampling may be a no-op |
| LogitBoost | LDA | grouped_components | 42 | 79% / 86% / 54% / 60% | not run | 14 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ; re-implementation, not reference code; source size differs; near-balanced sampling may be a no-op |
| PaRSEL | LDA | grouped_components | 42 | 98% / 95% / 94% / 97% | not run | 10 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ; re-implementation, not reference code; our primary comparison uses labelled surrogate meta-learner; source size differs; near-balanced sampling may be a no-op |
| PaRSEL | LDA | grouped_true_meta | 42 | 98% / 95% / 94% / 97% | not run | 10 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ; re-implementation, not reference code; our primary comparison uses true LogitBoost meta-learner; source size differs; near-balanced sampling may be a no-op |

## Historical heart rows (not newly certified)

| Run key | Accuracy | ROC-AUC | Scope |
|---|---:|---:|---|
| `HEART:CLEAN:raw_raw:XGBoost:none:max_f1:clean_v2` | 0.715734590386401 | 0.8019878596885586 | raw_raw |
| `HEART:CLEAN:raw_raw:LogitBoost_surrogate:RFE:max_f1:clean_v2` | 0.6963788300835655 | 0.7954453732917228 | raw_raw |
| `HEART:CLEAN:raw_raw:PaRSEL:LDA:max_f1:clean_v2` | 0.5928862224126848 | 0.7764321225262197 | raw_raw; historical stack OOF limitations remain |
| `HEART:CLEAN:clean_clean:XGBoost:none:max_f1:clean_v2` | 0.7162506367804381 | 0.8009457650709573 | clean_clean |
| `HEART:CLEAN:clean_clean:LogitBoost_surrogate:RFE:max_f1:clean_v2` | 0.706353249399607 | 0.7931554452937573 | clean_clean |
| `HEART:CLEAN:clean_clean:PaRSEL:LDA:max_f1:clean_v2` | 0.67360454115421 | 0.7799754843158011 | clean_clean; historical stack OOF limitations remain |
| `HEART:CLEAN:raw_raw:PaRSEL:RFE:max_f1:clean_v2_recovery_20261203` | 0.6980929933576173 | 0.7909622568050511 | raw_raw; historical stack OOF limitations remain |
| `HEART:CLEAN:clean_clean:PaRSEL:RFE:max_f1:clean_v2` | 0.7155956626155302 | 0.7946991956862363 | clean_clean; historical stack OOF limitations remain |
| `HEART:CLEAN:clean_rawtest:LogitBoost_surrogate:RFE:max_f1:clean_v2` | 0.7075208913649025 | 0.7936656370174208 | clean_rawtest |
| `HEART:CLEAN:clean_rawtest:XGBoost:none:max_f1:clean_v2` | 0.7174487536604528 | 0.8018433496616196 | clean_rawtest |
| `HEART:CLEAN:clean_rawtest:PaRSEL:LDA:max_f1:clean_v2` | 0.6750232126276694 | 0.7799451833187844 | clean_rawtest; historical stack OOF limitations remain |
| `HEART:CLEAN:clean_rawtest:PaRSEL:RFE:max_f1:clean_v2` | 0.7164488250839226 | 0.7950884241387655 | clean_rawtest; historical stack OOF limitations remain |
| `HEART:FINAL_TEST:max_f1:LogitBoost_surrogate:RFE:seed42` | 0.7052857142857143 | 0.7878264919433444 | historical final model |
| `HEART:FINAL_TEST:recall_at_least_0.90:LogitBoost_surrogate:RFE:seed42` | 0.6525 | 0.7878264919433444 | historical final model |

## New component and training-selected heart evaluations

| Run key | Status | Model/sampler/reducer | Accuracy | ROC-AUC |
|---|---|---|---:|---:|
| not run | missing | No new heart component or tuned result | not run | not run |

No theoretical performance ceiling is inferred from these rows. No >95% or paper-target claim is made for missing cells. Filtered and raw populations must not be compared as if training alone caused their score difference. See generated comparison files for matched A/C diagnostics; missing pairs remain pending.
