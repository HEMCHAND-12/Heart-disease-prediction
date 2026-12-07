# Heart target review — generated from ledgers

Regenerate with `python -m scripts.paper_comparison --refresh`. No test score is used to choose a model. Table 12's published values are claims, not optimisation targets. The source sizes, averaging conventions and implementations differ.

## Observed honest results

Retrospective maxima are descriptive, not model selection; no deployment or further tuning uses these test rankings. Different populations are listed separately.

| Evaluation population | Metric | Observed maximum | Run key | Accuracy / AUC for that row |
|---|---|---:|---|---|
| diabetes:new grouped raw population | accuracy | 0.9528523573821309 | `COMPONENT:diabetes:f233fc470e904201f35310d061cb46ca0a6bc7ca5c3e428b769fb4f87f69929b:PaRSEL:ProWRAS_reimplementation:LDA:LogitBoost_true:PAC,Ridge,SGD,XGBoost:seed42:components_v1` | 0.9528523573821309/0.8511017077176755 |
| diabetes:new grouped raw population | roc_auc | 0.9494913810560015 | `COMPONENT:diabetes:f233fc470e904201f35310d061cb46ca0a6bc7ca5c3e428b769fb4f87f69929b:XGBoost:LoRAS_reimplementation:LDA:LogitBoost_surrogate:PAC,Ridge,SGD,XGBoost:seed42:components_v1` | 0.8666566671666417/0.9494913810560015 |
| heart:new grouped raw population | accuracy | 0.7298050139275766 | `COMPONENT:heart:21a705d23381b0dfd6a6416da701b490744f1fc3b47e9ff3db3968c420ffa10c:PaRSEL:ProWRAS_reimplementation:LDA:LogitBoost_true:PAC,Ridge,SGD,XGBoost:seed42:components_v1` | 0.7298050139275766/0.7887982895497743 |
| heart:new grouped raw population | roc_auc | 0.7887982895497743 | `COMPONENT:heart:21a705d23381b0dfd6a6416da701b490744f1fc3b47e9ff3db3968c420ffa10c:PaRSEL:ProWRAS_reimplementation:LDA:LogitBoost_true:PAC,Ridge,SGD,XGBoost:seed42:components_v1` | 0.7298050139275766/0.7887982895497743 |
| heart:historical raw_raw standalone | accuracy | 0.715734590386401 | `HEART:CLEAN:raw_raw:XGBoost:none:max_f1:clean_v2` | 0.715734590386401/0.8019878596885586 |
| heart:historical raw_raw standalone | roc_auc | 0.8019878596885586 | `HEART:CLEAN:raw_raw:XGBoost:none:max_f1:clean_v2` | 0.715734590386401/0.8019878596885586 |
| heart:historical clean_clean standalone | accuracy | 0.7162506367804381 | `HEART:CLEAN:clean_clean:XGBoost:none:max_f1:clean_v2` | 0.7162506367804381/0.8009457650709573 |
| heart:historical clean_clean standalone | roc_auc | 0.8009457650709573 | `HEART:CLEAN:clean_clean:XGBoost:none:max_f1:clean_v2` | 0.7162506367804381/0.8009457650709573 |
| heart:historical clean_rawtest standalone | accuracy | 0.7174487536604528 | `HEART:CLEAN:clean_rawtest:XGBoost:none:max_f1:clean_v2` | 0.7174487536604528/0.8018433496616196 |
| heart:historical clean_rawtest standalone | roc_auc | 0.8018433496616196 | `HEART:CLEAN:clean_rawtest:XGBoost:none:max_f1:clean_v2` | 0.7174487536604528/0.8018433496616196 |

## Current Table 12 comparisons

Values: accuracy / F1 / precision / recall. Our F1 is binary; the paper's averaging conventions are not fully specified. Paper times are raw printed strings; our fit timers and hardware differ.

| Model | Reducer | Variant | Seed | Paper (%) | Ours (%) | Paper time | Our seconds | Status | Run key | Note |
|---|---|---|---:|---|---|---|---|---|---|---|
| PAC | LDA | grouped_components | 42 | 92% / 94% / 92% / 94% | not run | 15 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ; re-implementation, not reference code; source size differs; near-balanced sampling may be a no-op |
| Ridge | LDA | grouped_components | 42 | 79% / 86% / 53% / 60% | not run | 12 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ; re-implementation, not reference code; source size differs; near-balanced sampling may be a no-op |
| SGD | LDA | grouped_components | 42 | 81% / 88% / 97% / 81% | not run | 10 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ; re-implementation, not reference code; source size differs; near-balanced sampling may be a no-op |
| XGBoost | LDA | grouped_components | 42 | 79% / 86% / 52% / 59% | 72.9234% / 72.2900% / 73.9716% / 70.6832% | 15 sec | 17.86110451600007 | ok | COMPONENT:heart:21a705d23381b0dfd6a6416da701b490744f1fc3b47e9ff3db3968c420ffa10c:XGBoost:ProWRAS_reimplementation:LDA:LogitBoost_surrogate:PAC,Ridge,SGD,XGBoost:seed42:components_v1 | similar configuration, not exact replication; split/parameters may differ; re-implementation, not reference code; source size differs; near-balanced sampling may be a no-op |
| LogitBoost | LDA | grouped_components | 42 | 79% / 86% / 54% / 60% | not run | 14 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ; re-implementation, not reference code; source size differs; near-balanced sampling may be a no-op |
| PaRSEL | LDA | grouped_components | 42 | 98% / 95% / 94% / 97% | 72.6448% / 71.7635% / 74.1017% / 69.5683% | 10 sec | 79.24612517600008 | ok | COMPONENT:heart:21a705d23381b0dfd6a6416da701b490744f1fc3b47e9ff3db3968c420ffa10c:PaRSEL:ProWRAS_reimplementation:LDA:LogitBoost_surrogate:PAC,Ridge,SGD,XGBoost:seed42:components_v1 | similar configuration, not exact replication; split/parameters may differ; re-implementation, not reference code; our primary comparison uses labelled surrogate meta-learner; source size differs; near-balanced sampling may be a no-op |
| PaRSEL | LDA | grouped_true_meta | 42 | 98% / 95% / 94% / 97% | 72.9805% / 71.7581% / 75.1055% / 68.6964% | 10 sec | 32.596472076000055 | ok | COMPONENT:heart:21a705d23381b0dfd6a6416da701b490744f1fc3b47e9ff3db3968c420ffa10c:PaRSEL:ProWRAS_reimplementation:LDA:LogitBoost_true:PAC,Ridge,SGD,XGBoost:seed42:components_v1 | similar configuration, not exact replication; split/parameters may differ; re-implementation, not reference code; our primary comparison uses true LogitBoost meta-learner; source size differs; near-balanced sampling may be a no-op |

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
| `COMPONENT:heart:21a705d23381b0dfd6a6416da701b490744f1fc3b47e9ff3db3968c420ffa10c:PaRSEL:ProWRAS_reimplementation:LDA:LogitBoost_surrogate:PAC,Ridge,SGD,XGBoost:seed42:components_v1` | ok | PaRSEL/ProWRAS_reimplementation/LDA | 0.726448110849225 | 0.7834842098003183 |
| `COMPONENT:heart:21a705d23381b0dfd6a6416da701b490744f1fc3b47e9ff3db3968c420ffa10c:XGBoost:ProWRAS_reimplementation:LDA:LogitBoost_surrogate:PAC,Ridge,SGD,XGBoost:seed42:components_v1` | ok | XGBoost/ProWRAS_reimplementation/LDA | 0.7292336261695593 | 0.788108683701791 |
| `COMPONENT:heart:21a705d23381b0dfd6a6416da701b490744f1fc3b47e9ff3db3968c420ffa10c:PaRSEL:LoRAS_reimplementation:LDA:LogitBoost_surrogate:PAC,Ridge,SGD,XGBoost:seed42:components_v1` | ok | PaRSEL/LoRAS_reimplementation/LDA | 0.726448110849225 | 0.7834842098003183 |
| `COMPONENT:heart:21a705d23381b0dfd6a6416da701b490744f1fc3b47e9ff3db3968c420ffa10c:XGBoost:LoRAS_reimplementation:LDA:LogitBoost_surrogate:PAC,Ridge,SGD,XGBoost:seed42:components_v1` | ok | XGBoost/LoRAS_reimplementation/LDA | 0.7292336261695593 | 0.788108683701791 |
| `COMPONENT:heart:21a705d23381b0dfd6a6416da701b490744f1fc3b47e9ff3db3968c420ffa10c:PaRSEL:ProWRAS_reimplementation:LDA:LogitBoost_true:PAC,Ridge,SGD,XGBoost:seed42:components_v1` | ok | PaRSEL/ProWRAS_reimplementation/LDA | 0.7298050139275766 | 0.7887982895497743 |

## Change from the earlier heart observation

The earlier rounded 71.63% refers to the following exact ledger row. Percentage-point differences below are descriptive across the stated populations; they do not isolate a sampler's causal effect or select the next model.

Baseline `HEART:CLEAN:clean_clean:XGBoost:none:max_f1:clean_v2`: accuracy 0.7162506367804381; AUC 0.8009457650709573.

| Configuration / meta / population | Run key | Accuracy | AUC | Accuracy difference from baseline (percentage points) |
|---|---|---:|---:|---:|
| PaRSEL/ProWRAS_reimplementation/LDA/LogitBoost_surrogate; raw heart | `COMPONENT:heart:21a705d23381b0dfd6a6416da701b490744f1fc3b47e9ff3db3968c420ffa10c:PaRSEL:ProWRAS_reimplementation:LDA:LogitBoost_surrogate:PAC,Ridge,SGD,XGBoost:seed42:components_v1` | 0.726448110849225 | 0.7834842098003183 | +1.019747 |
| XGBoost/ProWRAS_reimplementation/LDA/LogitBoost_surrogate; raw heart | `COMPONENT:heart:21a705d23381b0dfd6a6416da701b490744f1fc3b47e9ff3db3968c420ffa10c:XGBoost:ProWRAS_reimplementation:LDA:LogitBoost_surrogate:PAC,Ridge,SGD,XGBoost:seed42:components_v1` | 0.7292336261695593 | 0.788108683701791 | +1.298299 |
| PaRSEL/LoRAS_reimplementation/LDA/LogitBoost_surrogate; raw heart | `COMPONENT:heart:21a705d23381b0dfd6a6416da701b490744f1fc3b47e9ff3db3968c420ffa10c:PaRSEL:LoRAS_reimplementation:LDA:LogitBoost_surrogate:PAC,Ridge,SGD,XGBoost:seed42:components_v1` | 0.726448110849225 | 0.7834842098003183 | +1.019747 |
| XGBoost/LoRAS_reimplementation/LDA/LogitBoost_surrogate; raw heart | `COMPONENT:heart:21a705d23381b0dfd6a6416da701b490744f1fc3b47e9ff3db3968c420ffa10c:XGBoost:LoRAS_reimplementation:LDA:LogitBoost_surrogate:PAC,Ridge,SGD,XGBoost:seed42:components_v1` | 0.7292336261695593 | 0.788108683701791 | +1.298299 |
| PaRSEL/ProWRAS_reimplementation/LDA/LogitBoost_true; raw heart | `COMPONENT:heart:21a705d23381b0dfd6a6416da701b490744f1fc3b47e9ff3db3968c420ffa10c:PaRSEL:ProWRAS_reimplementation:LDA:LogitBoost_true:PAC,Ridge,SGD,XGBoost:seed42:components_v1` | 0.7298050139275766 | 0.7887982895497743 | +1.355438 |
- ProWRAS: recorded evidence: ok=3. See exact configuration rows above; failed/missing rows establish no improvement.
- LoRAS: recorded evidence: ok=2. See exact configuration rows above; failed/missing rows establish no improvement.
- True LogitBoost: recorded evidence: ok=1. See exact configuration rows above; failed/missing rows establish no improvement.
- Training CV tuning: planned — not run. See exact configuration rows above; failed/missing rows establish no improvement.

Across these eligible saved rows, >95% accuracy reached: **no**; at least the paper's 98% reached: **no**. Observed maximum: 0.7298050139275766 (`COMPONENT:heart:21a705d23381b0dfd6a6416da701b490744f1fc3b47e9ff3db3968c420ffa10c:PaRSEL:ProWRAS_reimplementation:LDA:LogitBoost_true:PAC,Ridge,SGD,XGBoost:seed42:components_v1`). Historical stack OOF limitations are excluded from this verdict.

## Matched protocol gap

A: **paper protocol - not a valid generalisation estimate**. These are fixed PaRSEL + ROS + LDA pairs.

{'track': 'heart', 'seed': '42', 'status': 'pending', 'reason': 'missing matched A/C cells'}

No theoretical performance ceiling is inferred from these rows. No >95% or paper-target claim is made for missing cells. Filtered and raw populations must not be compared as if training alone caused their score difference. See generated comparison files for matched A/C diagnostics; missing pairs remain pending.
