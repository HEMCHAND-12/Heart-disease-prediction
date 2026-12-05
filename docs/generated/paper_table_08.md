# Paper Table 8: evidence comparison

Values: accuracy / F1 / precision / recall. Our F1 is binary; the paper's averaging conventions are not fully specified. Paper times are raw printed strings; our fit timers and hardware differ.

| Model | Reducer | Variant | Seed | Paper (%) | Ours (%) | Paper time | Our seconds | Status | Run key | Note |
|---|---|---|---:|---|---|---|---|---|---|---|
| PAC | none | grouped_components | 42 | 69% / 76% / 20% / 69% | not run | 39 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| PAC | none | historical_comparison | 42 | 69% / 76% / 20% / 69% | not run | 39 sec | not run | missing |  | historical split/implementation; not certified under all new fold rules; surrogate is not true LogitBoost |
| PAC | none | A_literal_reduce_first | 42 | 69% / 76% / 20% / 69% | 88.3150% / 56.6178% / 41.3615% / 89.7059% | 39 sec | 0.875173901999915 | ok | paper_protocol:diabetes:A_literal_reduce_first:seed42:SMOTE:none:PAC:v2 | paper protocol - not a valid generalisation estimate |
| PAC | none | C_fully_group_safe | 42 | 69% / 76% / 20% / 69% | not run | 39 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| PAC | none | A_literal_reduce_first | 0 | 69% / 76% / 20% / 69% | not run | 39 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| PAC | none | C_fully_group_safe | 0 | 69% / 76% / 20% / 69% | not run | 39 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| PAC | none | A_literal_reduce_first | 1 | 69% / 76% / 20% / 69% | not run | 39 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| PAC | none | C_fully_group_safe | 1 | 69% / 76% / 20% / 69% | not run | 39 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| PAC | none | A_literal_reduce_first | 2 | 69% / 76% / 20% / 69% | not run | 39 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| PAC | none | C_fully_group_safe | 2 | 69% / 76% / 20% / 69% | not run | 39 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| Ridge | none | grouped_components | 42 | 85% / 87% / 35% / 85% | not run | 41 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| Ridge | none | historical_comparison | 42 | 85% / 87% / 35% / 85% | not run | 41 sec | not run | missing |  | historical split/implementation; not certified under all new fold rules; surrogate is not true LogitBoost |
| Ridge | none | A_literal_reduce_first | 42 | 85% / 87% / 35% / 85% | 88.4550% / 56.8007% / 41.6461% / 89.2941% | 41 sec | 1.5538328279999405 | ok | paper_protocol:diabetes:A_literal_reduce_first:seed42:SMOTE:none:Ridge:v2 | paper protocol - not a valid generalisation estimate |
| Ridge | none | C_fully_group_safe | 42 | 85% / 87% / 35% / 85% | not run | 41 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| Ridge | none | A_literal_reduce_first | 0 | 85% / 87% / 35% / 85% | not run | 41 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| Ridge | none | C_fully_group_safe | 0 | 85% / 87% / 35% / 85% | not run | 41 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| Ridge | none | A_literal_reduce_first | 1 | 85% / 87% / 35% / 85% | not run | 41 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| Ridge | none | C_fully_group_safe | 1 | 85% / 87% / 35% / 85% | not run | 41 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| Ridge | none | A_literal_reduce_first | 2 | 85% / 87% / 35% / 85% | not run | 41 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| Ridge | none | C_fully_group_safe | 2 | 85% / 87% / 35% / 85% | not run | 41 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| SGD | none | grouped_components | 42 | 65% / 73% / 92% / 65% | not run | 1 min | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| SGD | none | historical_comparison | 42 | 65% / 73% / 92% / 65% | not run | 1 min | not run | missing |  | historical split/implementation; not certified under all new fold rules; surrogate is not true LogitBoost |
| SGD | none | A_literal_reduce_first | 42 | 65% / 73% / 92% / 65% | 92.7800% / 50.2755% / 60.6312% / 42.9412% | 1 min | 0.731322764999959 | ok | paper_protocol:diabetes:A_literal_reduce_first:seed42:SMOTE:none:SGD:v2 | paper protocol - not a valid generalisation estimate |
| SGD | none | C_fully_group_safe | 42 | 65% / 73% / 92% / 65% | not run | 1 min | not run | missing |  | corrected grouped C; requires valid provenance |
| SGD | none | A_literal_reduce_first | 0 | 65% / 73% / 92% / 65% | not run | 1 min | not run | missing |  | paper protocol - not a valid generalisation estimate |
| SGD | none | C_fully_group_safe | 0 | 65% / 73% / 92% / 65% | not run | 1 min | not run | missing |  | corrected grouped C; requires valid provenance |
| SGD | none | A_literal_reduce_first | 1 | 65% / 73% / 92% / 65% | not run | 1 min | not run | missing |  | paper protocol - not a valid generalisation estimate |
| SGD | none | C_fully_group_safe | 1 | 65% / 73% / 92% / 65% | not run | 1 min | not run | missing |  | corrected grouped C; requires valid provenance |
| SGD | none | A_literal_reduce_first | 2 | 65% / 73% / 92% / 65% | not run | 1 min | not run | missing |  | paper protocol - not a valid generalisation estimate |
| SGD | none | C_fully_group_safe | 2 | 65% / 73% / 92% / 65% | not run | 1 min | not run | missing |  | corrected grouped C; requires valid provenance |
| XGBoost | none | grouped_components | 42 | 91% / 92% / 49% / 84% | not run | 55 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| XGBoost | none | historical_comparison | 42 | 91% / 92% / 49% / 84% | not run | 55 sec | not run | missing |  | historical split/implementation; not certified under all new fold rules; surrogate is not true LogitBoost |
| XGBoost | none | A_literal_reduce_first | 42 | 91% / 92% / 49% / 84% | 93.2100% / 68.2710% / 56.6279% / 85.9412% | 55 sec | 1.04247542600001 | ok | paper_protocol:diabetes:A_literal_reduce_first:seed42:SMOTE:none:XGBoost:v2 | paper protocol - not a valid generalisation estimate |
| XGBoost | none | C_fully_group_safe | 42 | 91% / 92% / 49% / 84% | not run | 55 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| XGBoost | none | A_literal_reduce_first | 0 | 91% / 92% / 49% / 84% | not run | 55 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| XGBoost | none | C_fully_group_safe | 0 | 91% / 92% / 49% / 84% | not run | 55 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| XGBoost | none | A_literal_reduce_first | 1 | 91% / 92% / 49% / 84% | not run | 55 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| XGBoost | none | C_fully_group_safe | 1 | 91% / 92% / 49% / 84% | not run | 55 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| XGBoost | none | A_literal_reduce_first | 2 | 91% / 92% / 49% / 84% | not run | 55 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| XGBoost | none | C_fully_group_safe | 2 | 91% / 92% / 49% / 84% | not run | 55 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| LogitBoost | none | grouped_components | 42 | 90% / 91% / 47% / 86% | not run | 34 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| LogitBoost | none | historical_comparison | 42 | 90% / 91% / 47% / 86% | not run | 34 sec | not run | missing |  | historical split/implementation; not certified under all new fold rules; surrogate is not true LogitBoost |
| LogitBoost | none | A_literal_reduce_first | 42 | 90% / 91% / 47% / 86% | 97.1200% / 80.5668% / 94.4620% / 70.2353% | 34 sec | 150.095148655 | ok | paper_protocol:diabetes:A_literal_reduce_first:seed42:SMOTE:none:LogitBoost_surrogate:v2 | paper protocol - not a valid generalisation estimate |
| LogitBoost | none | C_fully_group_safe | 42 | 90% / 91% / 47% / 86% | not run | 34 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| LogitBoost | none | A_literal_reduce_first | 0 | 90% / 91% / 47% / 86% | not run | 34 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| LogitBoost | none | C_fully_group_safe | 0 | 90% / 91% / 47% / 86% | not run | 34 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| LogitBoost | none | A_literal_reduce_first | 1 | 90% / 91% / 47% / 86% | not run | 34 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| LogitBoost | none | C_fully_group_safe | 1 | 90% / 91% / 47% / 86% | not run | 34 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| LogitBoost | none | A_literal_reduce_first | 2 | 90% / 91% / 47% / 86% | not run | 34 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| LogitBoost | none | C_fully_group_safe | 2 | 90% / 91% / 47% / 86% | not run | 34 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| PaRSEL | none | grouped_components | 42 | 97% / 80% / 99% / 67% | not run | 2 min 12 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ; our primary comparison uses labelled surrogate meta-learner |
| PaRSEL | none | grouped_true_meta | 42 | 97% / 80% / 99% / 67% | not run | 2 min 12 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ; our primary comparison uses true LogitBoost meta-learner |
| PaRSEL | none | historical_comparison | 42 | 97% / 80% / 99% / 67% | not run | 2 min 12 sec | not run | missing |  | historical split/implementation; not certified under all new fold rules; surrogate is not true LogitBoost |
| PaRSEL | none | A_literal_reduce_first | 42 | 97% / 80% / 99% / 67% | 96.8050% / 78.7213% / 90.7137% / 69.5294% | 2 min 12 sec | 142.15485404600008 | ok | paper_protocol:diabetes:A_literal_reduce_first:seed42:SMOTE:none:PaRSEL:v2 | paper protocol - not a valid generalisation estimate |
| PaRSEL | none | C_fully_group_safe | 42 | 97% / 80% / 99% / 67% | not run | 2 min 12 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| PaRSEL | none | A_literal_reduce_first | 0 | 97% / 80% / 99% / 67% | not run | 2 min 12 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| PaRSEL | none | C_fully_group_safe | 0 | 97% / 80% / 99% / 67% | not run | 2 min 12 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| PaRSEL | none | A_literal_reduce_first | 1 | 97% / 80% / 99% / 67% | not run | 2 min 12 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| PaRSEL | none | C_fully_group_safe | 1 | 97% / 80% / 99% / 67% | not run | 2 min 12 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| PaRSEL | none | A_literal_reduce_first | 2 | 97% / 80% / 99% / 67% | not run | 2 min 12 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| PaRSEL | none | C_fully_group_safe | 2 | 97% / 80% / 99% / 67% | not run | 2 min 12 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| PAC | RFE | grouped_components | 42 | 81% / 85% / 30% / 81% | not run | 41 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| PAC | RFE | historical_comparison | 42 | 81% / 85% / 30% / 81% | not run | 41 sec | not run | missing |  | historical split/implementation; not certified under all new fold rules; surrogate is not true LogitBoost |
| PAC | RFE | A_literal_reduce_first | 42 | 81% / 85% / 30% / 81% | 86.9000% / 53.9057% / 38.4538% / 90.1176% | 41 sec | 23.16329236899992 | ok | paper_protocol:diabetes:A_literal_reduce_first:seed42:SMOTE:RFE:PAC:v2 | paper protocol - not a valid generalisation estimate |
| PAC | RFE | C_fully_group_safe | 42 | 81% / 85% / 30% / 81% | not run | 41 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| PAC | RFE | A_literal_reduce_first | 0 | 81% / 85% / 30% / 81% | not run | 41 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| PAC | RFE | C_fully_group_safe | 0 | 81% / 85% / 30% / 81% | not run | 41 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| PAC | RFE | A_literal_reduce_first | 1 | 81% / 85% / 30% / 81% | not run | 41 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| PAC | RFE | C_fully_group_safe | 1 | 81% / 85% / 30% / 81% | not run | 41 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| PAC | RFE | A_literal_reduce_first | 2 | 81% / 85% / 30% / 81% | not run | 41 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| PAC | RFE | C_fully_group_safe | 2 | 81% / 85% / 30% / 81% | not run | 41 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| Ridge | RFE | grouped_components | 42 | 85% / 87% / 35% / 85% | not run | 15 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| Ridge | RFE | historical_comparison | 42 | 85% / 87% / 35% / 85% | not run | 15 sec | not run | missing |  | historical split/implementation; not certified under all new fold rules; surrogate is not true LogitBoost |
| Ridge | RFE | A_literal_reduce_first | 42 | 85% / 87% / 35% / 85% | 87.3650% / 54.5422% / 39.2848% / 89.1765% | 15 sec | 28.627966888000174 | ok | paper_protocol:diabetes:A_literal_reduce_first:seed42:SMOTE:RFE:Ridge:v2 | paper protocol - not a valid generalisation estimate |
| Ridge | RFE | C_fully_group_safe | 42 | 85% / 87% / 35% / 85% | not run | 15 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| Ridge | RFE | A_literal_reduce_first | 0 | 85% / 87% / 35% / 85% | not run | 15 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| Ridge | RFE | C_fully_group_safe | 0 | 85% / 87% / 35% / 85% | not run | 15 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| Ridge | RFE | A_literal_reduce_first | 1 | 85% / 87% / 35% / 85% | not run | 15 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| Ridge | RFE | C_fully_group_safe | 1 | 85% / 87% / 35% / 85% | not run | 15 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| Ridge | RFE | A_literal_reduce_first | 2 | 85% / 87% / 35% / 85% | not run | 15 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| Ridge | RFE | C_fully_group_safe | 2 | 85% / 87% / 35% / 85% | not run | 15 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| SGD | RFE | grouped_components | 42 | 91% / 92% / 93% / 91% | not run | 7 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| SGD | RFE | historical_comparison | 42 | 91% / 92% / 93% / 91% | not run | 7 sec | not run | missing |  | historical split/implementation; not certified under all new fold rules; surrogate is not true LogitBoost |
| SGD | RFE | A_literal_reduce_first | 42 | 91% / 92% / 93% / 91% | 74.7350% / 38.5504% / 24.2986% / 93.2353% | 7 sec | 28.694253222000043 | ok | paper_protocol:diabetes:A_literal_reduce_first:seed42:SMOTE:RFE:SGD:v2 | paper protocol - not a valid generalisation estimate |
| SGD | RFE | C_fully_group_safe | 42 | 91% / 92% / 93% / 91% | not run | 7 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| SGD | RFE | A_literal_reduce_first | 0 | 91% / 92% / 93% / 91% | not run | 7 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| SGD | RFE | C_fully_group_safe | 0 | 91% / 92% / 93% / 91% | not run | 7 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| SGD | RFE | A_literal_reduce_first | 1 | 91% / 92% / 93% / 91% | not run | 7 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| SGD | RFE | C_fully_group_safe | 1 | 91% / 92% / 93% / 91% | not run | 7 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| SGD | RFE | A_literal_reduce_first | 2 | 91% / 92% / 93% / 91% | not run | 7 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| SGD | RFE | C_fully_group_safe | 2 | 91% / 92% / 93% / 91% | not run | 7 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| XGBoost | RFE | grouped_components | 42 | 91% / 92% / 50% / 85% | not run | 12 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| XGBoost | RFE | historical_comparison | 42 | 91% / 92% / 50% / 85% | not run | 12 sec | not run | missing |  | historical split/implementation; not certified under all new fold rules; surrogate is not true LogitBoost |
| XGBoost | RFE | A_literal_reduce_first | 42 | 91% / 92% / 50% / 85% | 92.9500% / 67.4515% / 55.5091% / 85.9412% | 12 sec | 29.787191138000253 | ok | paper_protocol:diabetes:A_literal_reduce_first:seed42:SMOTE:RFE:XGBoost:v2 | paper protocol - not a valid generalisation estimate |
| XGBoost | RFE | C_fully_group_safe | 42 | 91% / 92% / 50% / 85% | not run | 12 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| XGBoost | RFE | A_literal_reduce_first | 0 | 91% / 92% / 50% / 85% | not run | 12 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| XGBoost | RFE | C_fully_group_safe | 0 | 91% / 92% / 50% / 85% | not run | 12 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| XGBoost | RFE | A_literal_reduce_first | 1 | 91% / 92% / 50% / 85% | not run | 12 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| XGBoost | RFE | C_fully_group_safe | 1 | 91% / 92% / 50% / 85% | not run | 12 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| XGBoost | RFE | A_literal_reduce_first | 2 | 91% / 92% / 50% / 85% | not run | 12 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| XGBoost | RFE | C_fully_group_safe | 2 | 91% / 92% / 50% / 85% | not run | 12 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| LogitBoost | RFE | grouped_components | 42 | 90% / 91% / 47% / 86% | not run | 21 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| LogitBoost | RFE | historical_comparison | 42 | 90% / 91% / 47% / 86% | not run | 21 sec | not run | missing |  | historical split/implementation; not certified under all new fold rules; surrogate is not true LogitBoost |
| LogitBoost | RFE | A_literal_reduce_first | 42 | 90% / 91% / 47% / 86% | 97.0100% / 79.8789% / 93.3176% / 69.8235% | 21 sec | 151.2441932900001 | ok | paper_protocol:diabetes:A_literal_reduce_first:seed42:SMOTE:RFE:LogitBoost_surrogate:v2 | paper protocol - not a valid generalisation estimate |
| LogitBoost | RFE | C_fully_group_safe | 42 | 90% / 91% / 47% / 86% | not run | 21 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| LogitBoost | RFE | A_literal_reduce_first | 0 | 90% / 91% / 47% / 86% | not run | 21 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| LogitBoost | RFE | C_fully_group_safe | 0 | 90% / 91% / 47% / 86% | not run | 21 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| LogitBoost | RFE | A_literal_reduce_first | 1 | 90% / 91% / 47% / 86% | not run | 21 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| LogitBoost | RFE | C_fully_group_safe | 1 | 90% / 91% / 47% / 86% | not run | 21 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| LogitBoost | RFE | A_literal_reduce_first | 2 | 90% / 91% / 47% / 86% | not run | 21 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| LogitBoost | RFE | C_fully_group_safe | 2 | 90% / 91% / 47% / 86% | not run | 21 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| PaRSEL | RFE | grouped_components | 42 | 97% / 81% / 99% / 64% | not run | 1 min 2 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ; our primary comparison uses labelled surrogate meta-learner |
| PaRSEL | RFE | grouped_true_meta | 42 | 97% / 81% / 99% / 64% | not run | 1 min 2 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ; our primary comparison uses true LogitBoost meta-learner |
| PaRSEL | RFE | historical_comparison | 42 | 97% / 81% / 99% / 64% | not run | 1 min 2 sec | not run | missing |  | historical split/implementation; not certified under all new fold rules; surrogate is not true LogitBoost |
| PaRSEL | RFE | A_literal_reduce_first | 42 | 97% / 81% / 99% / 64% | 96.9350% / 79.2555% / 93.3068% / 68.8824% | 1 min 2 sec | 130.2659538150001 | ok | paper_protocol:diabetes:A_literal_reduce_first:seed42:SMOTE:RFE:PaRSEL:v2 | paper protocol - not a valid generalisation estimate |
| PaRSEL | RFE | C_fully_group_safe | 42 | 97% / 81% / 99% / 64% | not run | 1 min 2 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| PaRSEL | RFE | A_literal_reduce_first | 0 | 97% / 81% / 99% / 64% | not run | 1 min 2 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| PaRSEL | RFE | C_fully_group_safe | 0 | 97% / 81% / 99% / 64% | not run | 1 min 2 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| PaRSEL | RFE | A_literal_reduce_first | 1 | 97% / 81% / 99% / 64% | not run | 1 min 2 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| PaRSEL | RFE | C_fully_group_safe | 1 | 97% / 81% / 99% / 64% | not run | 1 min 2 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| PaRSEL | RFE | A_literal_reduce_first | 2 | 97% / 81% / 99% / 64% | not run | 1 min 2 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| PaRSEL | RFE | C_fully_group_safe | 2 | 97% / 81% / 99% / 64% | not run | 1 min 2 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| PAC | LDA | grouped_components | 42 | 94% / 93% / 79% / 94% | not run | 14 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| PAC | LDA | historical_comparison | 42 | 94% / 93% / 79% / 94% | 88.8506% / 56.0678% / 42.1505% / 83.7059% | 14 sec | 0.45851102000005994 | ok | phase1:paper_faithful:SMOTE:LDA:PAC:42 | historical split/implementation; not certified under all new fold rules; surrogate is not true LogitBoost |
| PAC | LDA | A_literal_reduce_first | 42 | 94% / 93% / 79% / 94% | 88.7200% / 56.3129% / 41.9746% / 85.5294% | 14 sec | 0.6506400989997019 | ok | paper_protocol:diabetes:A_literal_reduce_first:seed42:SMOTE:LDA:PAC:v2 | paper protocol - not a valid generalisation estimate |
| PAC | LDA | C_fully_group_safe | 42 | 94% / 93% / 79% / 94% | not run | 14 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| PAC | LDA | A_literal_reduce_first | 0 | 94% / 93% / 79% / 94% | not run | 14 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| PAC | LDA | C_fully_group_safe | 0 | 94% / 93% / 79% / 94% | not run | 14 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| PAC | LDA | A_literal_reduce_first | 1 | 94% / 93% / 79% / 94% | not run | 14 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| PAC | LDA | C_fully_group_safe | 1 | 94% / 93% / 79% / 94% | not run | 14 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| PAC | LDA | A_literal_reduce_first | 2 | 94% / 93% / 79% / 94% | not run | 14 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| PAC | LDA | C_fully_group_safe | 2 | 94% / 93% / 79% / 94% | not run | 14 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| Ridge | LDA | grouped_components | 42 | 94% / 92% / 78% / 49% | not run | 29 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| Ridge | LDA | historical_comparison | 42 | 94% / 92% / 78% / 49% | 89.8905% / 57.8925% / 44.8098% / 81.7647% | 29 sec | 0.4873905030003698 | ok | phase1:paper_faithful:SMOTE:LDA:Ridge:42 | historical split/implementation; not certified under all new fold rules; surrogate is not true LogitBoost |
| Ridge | LDA | A_literal_reduce_first | 42 | 94% / 92% / 78% / 49% | 89.9150% / 58.4552% / 44.9762% / 83.4706% | 29 sec | 0.8725399210002251 | ok | paper_protocol:diabetes:A_literal_reduce_first:seed42:SMOTE:LDA:Ridge:v2 | paper protocol - not a valid generalisation estimate |
| Ridge | LDA | C_fully_group_safe | 42 | 94% / 92% / 78% / 49% | not run | 29 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| Ridge | LDA | A_literal_reduce_first | 0 | 94% / 92% / 78% / 49% | not run | 29 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| Ridge | LDA | C_fully_group_safe | 0 | 94% / 92% / 78% / 49% | not run | 29 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| Ridge | LDA | A_literal_reduce_first | 1 | 94% / 92% / 78% / 49% | not run | 29 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| Ridge | LDA | C_fully_group_safe | 1 | 94% / 92% / 78% / 49% | not run | 29 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| Ridge | LDA | A_literal_reduce_first | 2 | 94% / 92% / 78% / 49% | not run | 29 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| Ridge | LDA | C_fully_group_safe | 2 | 94% / 92% / 78% / 49% | not run | 29 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| SGD | LDA | grouped_components | 42 | 94% / 94% / 94% / 95% | not run | 18 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| SGD | LDA | historical_comparison | 42 | 94% / 94% / 94% / 95% | 80.2260% / 44.2879% / 29.1165% / 92.4706% | 18 sec | 0.32753629499984527 | ok | phase1:paper_faithful:SMOTE:LDA:SGD:42 | historical split/implementation; not certified under all new fold rules; surrogate is not true LogitBoost |
| SGD | LDA | A_literal_reduce_first | 42 | 94% / 94% / 94% / 95% | 83.1800% / 47.8934% / 32.5063% / 90.9412% | 18 sec | 0.622975951999706 | ok | paper_protocol:diabetes:A_literal_reduce_first:seed42:SMOTE:LDA:SGD:v2 | paper protocol - not a valid generalisation estimate |
| SGD | LDA | C_fully_group_safe | 42 | 94% / 94% / 94% / 95% | not run | 18 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| SGD | LDA | A_literal_reduce_first | 0 | 94% / 94% / 94% / 95% | not run | 18 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| SGD | LDA | C_fully_group_safe | 0 | 94% / 94% / 94% / 95% | not run | 18 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| SGD | LDA | A_literal_reduce_first | 1 | 94% / 94% / 94% / 95% | not run | 18 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| SGD | LDA | C_fully_group_safe | 1 | 94% / 94% / 94% / 95% | not run | 18 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| SGD | LDA | A_literal_reduce_first | 2 | 94% / 94% / 94% / 95% | not run | 18 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| SGD | LDA | C_fully_group_safe | 2 | 94% / 94% / 94% / 95% | not run | 18 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| XGBoost | LDA | grouped_components | 42 | 94% / 93% / 75% / 47% | not run | 6 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| XGBoost | LDA | historical_comparison | 42 | 94% / 93% / 75% / 47% | 86.4557% / 52.0446% / 37.2246% / 86.4706% | 6 sec | 0.5643074710001201 | ok | phase1:paper_faithful:SMOTE:LDA:XGBoost:42 | historical split/implementation; not certified under all new fold rules; surrogate is not true LogitBoost |
| XGBoost | LDA | A_literal_reduce_first | 42 | 94% / 93% / 75% / 47% | 86.8350% / 53.0241% / 38.0538% / 87.4118% | 6 sec | 0.8728617869996924 | ok | paper_protocol:diabetes:A_literal_reduce_first:seed42:SMOTE:LDA:XGBoost:v2 | paper protocol - not a valid generalisation estimate |
| XGBoost | LDA | C_fully_group_safe | 42 | 94% / 93% / 75% / 47% | not run | 6 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| XGBoost | LDA | A_literal_reduce_first | 0 | 94% / 93% / 75% / 47% | not run | 6 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| XGBoost | LDA | C_fully_group_safe | 0 | 94% / 93% / 75% / 47% | not run | 6 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| XGBoost | LDA | A_literal_reduce_first | 1 | 94% / 93% / 75% / 47% | not run | 6 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| XGBoost | LDA | C_fully_group_safe | 1 | 94% / 93% / 75% / 47% | not run | 6 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| XGBoost | LDA | A_literal_reduce_first | 2 | 94% / 93% / 75% / 47% | not run | 6 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| XGBoost | LDA | C_fully_group_safe | 2 | 94% / 93% / 75% / 47% | not run | 6 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| LogitBoost | LDA | grouped_components | 42 | 94% / 93% / 75% / 51% | not run | 21 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| LogitBoost | LDA | historical_comparison | 42 | 94% / 93% / 75% / 51% | 87.5356% / 53.2358% / 39.0801% / 83.4706% | 21 sec | 79.74610904600013 | ok | phase1:paper_faithful:SMOTE:LDA:LogitBoost_surrogate:42 | historical split/implementation; not certified under all new fold rules; surrogate is not true LogitBoost |
| LogitBoost | LDA | A_literal_reduce_first | 42 | 94% / 93% / 75% / 51% | 87.8900% / 54.0766% / 39.8993% / 83.8824% | 21 sec | 46.86778237899989 | ok | paper_protocol:diabetes:A_literal_reduce_first:seed42:SMOTE:LDA:LogitBoost_surrogate:v2 | paper protocol - not a valid generalisation estimate |
| LogitBoost | LDA | C_fully_group_safe | 42 | 94% / 93% / 75% / 51% | not run | 21 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| LogitBoost | LDA | A_literal_reduce_first | 0 | 94% / 93% / 75% / 51% | not run | 21 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| LogitBoost | LDA | C_fully_group_safe | 0 | 94% / 93% / 75% / 51% | not run | 21 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| LogitBoost | LDA | A_literal_reduce_first | 1 | 94% / 93% / 75% / 51% | not run | 21 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| LogitBoost | LDA | C_fully_group_safe | 1 | 94% / 93% / 75% / 51% | not run | 21 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| LogitBoost | LDA | A_literal_reduce_first | 2 | 94% / 93% / 75% / 51% | not run | 21 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| LogitBoost | LDA | C_fully_group_safe | 2 | 94% / 93% / 75% / 51% | not run | 21 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| PaRSEL | LDA | grouped_components | 42 | 97% / 81% / 99% / 65% | not run | 1 min 5 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ; our primary comparison uses labelled surrogate meta-learner |
| PaRSEL | LDA | grouped_true_meta | 42 | 97% / 81% / 99% / 65% | not run | 1 min 5 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ; our primary comparison uses true LogitBoost meta-learner |
| PaRSEL | LDA | historical_comparison | 42 | 97% / 81% / 99% / 65% | 73.2013% / 30.3715% / 19.4898% / 68.7647% | 1 min 5 sec | 114.30783335599972 | ok | phase1:paper_faithful:SMOTE:LDA:PaRSEL:42 | historical split/implementation; not certified under all new fold rules; surrogate is not true LogitBoost |
| PaRSEL | LDA | A_literal_reduce_first | 42 | 97% / 81% / 99% / 65% | 93.7250% / 61.3965% / 64.3456% / 58.7059% | 1 min 5 sec | 77.9238434670001 | ok | paper_protocol:diabetes:A_literal_reduce_first:seed42:SMOTE:LDA:PaRSEL:v2 | paper protocol - not a valid generalisation estimate |
| PaRSEL | LDA | C_fully_group_safe | 42 | 97% / 81% / 99% / 65% | not run | 1 min 5 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| PaRSEL | LDA | A_literal_reduce_first | 0 | 97% / 81% / 99% / 65% | not run | 1 min 5 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| PaRSEL | LDA | C_fully_group_safe | 0 | 97% / 81% / 99% / 65% | not run | 1 min 5 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| PaRSEL | LDA | A_literal_reduce_first | 1 | 97% / 81% / 99% / 65% | not run | 1 min 5 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| PaRSEL | LDA | C_fully_group_safe | 1 | 97% / 81% / 99% / 65% | not run | 1 min 5 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| PaRSEL | LDA | A_literal_reduce_first | 2 | 97% / 81% / 99% / 65% | not run | 1 min 5 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| PaRSEL | LDA | C_fully_group_safe | 2 | 97% / 81% / 99% / 65% | not run | 1 min 5 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| PAC | FA | grouped_components | 42 | 48% / 32% / 0% / 50% | not run | 6 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| PAC | FA | historical_comparison | 42 | 48% / 32% / 0% / 50% | 87.9856% / 55.0084% / 40.3461% / 86.4118% | 6 sec | 0.37458027899992885 | ok | phase1:paper_faithful:SMOTE:FA:PAC:42 | historical split/implementation; not certified under all new fold rules; surrogate is not true LogitBoost |
| PAC | FA | A_literal_reduce_first | 42 | 48% / 32% / 0% / 50% | 88.0600% / 55.5804% / 40.6420% / 87.8824% | 6 sec | 114.44520138600001 | ok | paper_protocol:diabetes:A_literal_reduce_first:seed42:SMOTE:FA:PAC:v2 | paper protocol - not a valid generalisation estimate |
| PAC | FA | C_fully_group_safe | 42 | 48% / 32% / 0% / 50% | not run | 6 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| PAC | FA | A_literal_reduce_first | 0 | 48% / 32% / 0% / 50% | not run | 6 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| PAC | FA | C_fully_group_safe | 0 | 48% / 32% / 0% / 50% | not run | 6 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| PAC | FA | A_literal_reduce_first | 1 | 48% / 32% / 0% / 50% | not run | 6 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| PAC | FA | C_fully_group_safe | 1 | 48% / 32% / 0% / 50% | not run | 6 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| PAC | FA | A_literal_reduce_first | 2 | 48% / 32% / 0% / 50% | not run | 6 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| PAC | FA | C_fully_group_safe | 2 | 48% / 32% / 0% / 50% | not run | 6 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| Ridge | FA | grouped_components | 42 | 49% / 33% / 0% / 0% | not run | 14 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| Ridge | FA | historical_comparison | 42 | 49% / 33% / 0% / 0% | 88.8506% / 56.5133% / 42.2695% / 85.2353% | 14 sec | 0.5718302820005192 | ok | phase1:paper_faithful:SMOTE:FA:Ridge:42 | historical split/implementation; not certified under all new fold rules; surrogate is not true LogitBoost |
| Ridge | FA | A_literal_reduce_first | 42 | 49% / 33% / 0% / 0% | 88.8200% / 56.8173% / 42.2944% / 86.5294% | 14 sec | 114.3580497349999 | ok | paper_protocol:diabetes:A_literal_reduce_first:seed42:SMOTE:FA:Ridge:v2 | paper protocol - not a valid generalisation estimate |
| Ridge | FA | C_fully_group_safe | 42 | 49% / 33% / 0% / 0% | not run | 14 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| Ridge | FA | A_literal_reduce_first | 0 | 49% / 33% / 0% / 0% | not run | 14 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| Ridge | FA | C_fully_group_safe | 0 | 49% / 33% / 0% / 0% | not run | 14 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| Ridge | FA | A_literal_reduce_first | 1 | 49% / 33% / 0% / 0% | not run | 14 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| Ridge | FA | C_fully_group_safe | 1 | 49% / 33% / 0% / 0% | not run | 14 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| Ridge | FA | A_literal_reduce_first | 2 | 49% / 33% / 0% / 0% | not run | 14 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| Ridge | FA | C_fully_group_safe | 2 | 49% / 33% / 0% / 0% | not run | 14 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| SGD | FA | grouped_components | 42 | 50% / 33% / 25% / 50% | not run | 17 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| SGD | FA | historical_comparison | 42 | 50% / 33% / 25% / 50% | 89.7905% / 52.3343% / 43.3824% / 65.9412% | 17 sec | 0.2777096289992187 | ok | phase1:paper_faithful:SMOTE:FA:SGD:42 | historical split/implementation; not certified under all new fold rules; surrogate is not true LogitBoost |
| SGD | FA | A_literal_reduce_first | 42 | 50% / 33% / 25% / 50% | 84.5950% / 49.8454% / 34.4587% / 90.0588% | 17 sec | 125.26107434899995 | ok | paper_protocol:diabetes:A_literal_reduce_first:seed42:SMOTE:FA:SGD:v2 | paper protocol - not a valid generalisation estimate |
| SGD | FA | C_fully_group_safe | 42 | 50% / 33% / 25% / 50% | not run | 17 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| SGD | FA | A_literal_reduce_first | 0 | 50% / 33% / 25% / 50% | not run | 17 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| SGD | FA | C_fully_group_safe | 0 | 50% / 33% / 25% / 50% | not run | 17 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| SGD | FA | A_literal_reduce_first | 1 | 50% / 33% / 25% / 50% | not run | 17 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| SGD | FA | C_fully_group_safe | 1 | 50% / 33% / 25% / 50% | not run | 17 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| SGD | FA | A_literal_reduce_first | 2 | 50% / 33% / 25% / 50% | not run | 17 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| SGD | FA | C_fully_group_safe | 2 | 50% / 33% / 25% / 50% | not run | 17 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| XGBoost | FA | grouped_components | 42 | 48% / 31% / 0% / 0% | not run | 43 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| XGBoost | FA | historical_comparison | 42 | 48% / 31% / 0% / 0% | 87.6906% / 54.5924% / 39.7636% / 87.0588% | 43 sec | 1.2703738849995716 | ok | phase1:paper_faithful:SMOTE:FA:XGBoost:42 | historical split/implementation; not certified under all new fold rules; surrogate is not true LogitBoost |
| XGBoost | FA | A_literal_reduce_first | 42 | 48% / 31% / 0% / 0% | not run | 43 sec | not run | blocked | paper_protocol:diabetes:A_literal_reduce_first:seed42:SMOTE:FA:XGBoost:v2 | paper protocol - not a valid generalisation estimate; pre-fit marker without terminal result |
| XGBoost | FA | C_fully_group_safe | 42 | 48% / 31% / 0% / 0% | not run | 43 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| XGBoost | FA | A_literal_reduce_first | 0 | 48% / 31% / 0% / 0% | not run | 43 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| XGBoost | FA | C_fully_group_safe | 0 | 48% / 31% / 0% / 0% | not run | 43 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| XGBoost | FA | A_literal_reduce_first | 1 | 48% / 31% / 0% / 0% | not run | 43 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| XGBoost | FA | C_fully_group_safe | 1 | 48% / 31% / 0% / 0% | not run | 43 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| XGBoost | FA | A_literal_reduce_first | 2 | 48% / 31% / 0% / 0% | not run | 43 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| XGBoost | FA | C_fully_group_safe | 2 | 48% / 31% / 0% / 0% | not run | 43 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| LogitBoost | FA | grouped_components | 42 | 49% / 33% / 0% / 0% | not run | 6 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| LogitBoost | FA | historical_comparison | 42 | 49% / 33% / 0% / 0% | 88.3556% / 55.4599% / 41.0881% / 85.2941% | 6 sec | 212.62833163200048 | ok | phase1:paper_faithful:SMOTE:FA:LogitBoost_surrogate:42 | historical split/implementation; not certified under all new fold rules; surrogate is not true LogitBoost |
| LogitBoost | FA | A_literal_reduce_first | 42 | 49% / 33% / 0% / 0% | not run | 6 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| LogitBoost | FA | C_fully_group_safe | 42 | 49% / 33% / 0% / 0% | not run | 6 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| LogitBoost | FA | A_literal_reduce_first | 0 | 49% / 33% / 0% / 0% | not run | 6 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| LogitBoost | FA | C_fully_group_safe | 0 | 49% / 33% / 0% / 0% | not run | 6 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| LogitBoost | FA | A_literal_reduce_first | 1 | 49% / 33% / 0% / 0% | not run | 6 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| LogitBoost | FA | C_fully_group_safe | 1 | 49% / 33% / 0% / 0% | not run | 6 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| LogitBoost | FA | A_literal_reduce_first | 2 | 49% / 33% / 0% / 0% | not run | 6 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| LogitBoost | FA | C_fully_group_safe | 2 | 49% / 33% / 0% / 0% | not run | 6 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| PaRSEL | FA | grouped_components | 42 | 50% / 0% / 0% / 0% | not run | 12 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ; our primary comparison uses labelled surrogate meta-learner |
| PaRSEL | FA | grouped_true_meta | 42 | 50% / 0% / 0% / 0% | not run | 12 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ; our primary comparison uses true LogitBoost meta-learner |
| PaRSEL | FA | historical_comparison | 42 | 50% / 0% / 0% / 0% | 94.7203% / 63.2823% / 77.3810% / 53.5294% | 12 sec | 541.068402210999 | ok | phase1:paper_faithful:SMOTE:FA:PaRSEL:42 | historical split/implementation; not certified under all new fold rules; surrogate is not true LogitBoost |
| PaRSEL | FA | A_literal_reduce_first | 42 | 50% / 0% / 0% / 0% | 95.2100% / 67.2591% / 80.2610% / 57.8824% | 12 sec | 206.32644183399998 | ok | paper_protocol:diabetes:A_literal_reduce_first:seed42:SMOTE:FA:PaRSEL:v2 | paper protocol - not a valid generalisation estimate |
| PaRSEL | FA | C_fully_group_safe | 42 | 50% / 0% / 0% / 0% | not run | 12 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| PaRSEL | FA | A_literal_reduce_first | 0 | 50% / 0% / 0% / 0% | not run | 12 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| PaRSEL | FA | C_fully_group_safe | 0 | 50% / 0% / 0% / 0% | not run | 12 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| PaRSEL | FA | A_literal_reduce_first | 1 | 50% / 0% / 0% / 0% | not run | 12 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| PaRSEL | FA | C_fully_group_safe | 1 | 50% / 0% / 0% / 0% | not run | 12 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| PaRSEL | FA | A_literal_reduce_first | 2 | 50% / 0% / 0% / 0% | not run | 12 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| PaRSEL | FA | C_fully_group_safe | 2 | 50% / 0% / 0% / 0% | not run | 12 sec | not run | missing |  | corrected grouped C; requires valid provenance |
