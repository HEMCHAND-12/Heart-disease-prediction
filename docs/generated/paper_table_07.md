# Paper Table 7: evidence comparison

Values: accuracy / F1 / precision / recall. Our F1 is binary; the paper's averaging conventions are not fully specified. Paper times are raw printed strings; our fit timers and hardware differ.

| Model | Reducer | Variant | Seed | Paper (%) | Ours (%) | Paper time | Our seconds | Status | Run key | Note |
|---|---|---|---:|---|---|---|---|---|---|---|
| PAC | none | grouped_components | 42 | 83% / 86% / 31% / 83% | not run | 59 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| PAC | none | historical_comparison | 42 | 83% / 86% / 31% / 83% | not run | 59 sec | not run | missing |  | historical split/implementation; not certified under all new fold rules; surrogate is not true LogitBoost |
| PAC | none | A_literal_reduce_first | 42 | 83% / 86% / 31% / 83% | 79.4750% / 44.1876% / 28.7356% / 95.5882% | 59 sec | 2.2819158879999577 | ok | paper_protocol:diabetes:A_literal_reduce_first:seed42:ADASYN:none:PAC:v2 | paper protocol - not a valid generalisation estimate |
| PAC | none | C_fully_group_safe | 42 | 83% / 86% / 31% / 83% | not run | 59 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| PAC | none | A_literal_reduce_first | 0 | 83% / 86% / 31% / 83% | not run | 59 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| PAC | none | C_fully_group_safe | 0 | 83% / 86% / 31% / 83% | not run | 59 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| PAC | none | A_literal_reduce_first | 1 | 83% / 86% / 31% / 83% | not run | 59 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| PAC | none | C_fully_group_safe | 1 | 83% / 86% / 31% / 83% | not run | 59 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| PAC | none | A_literal_reduce_first | 2 | 83% / 86% / 31% / 83% | not run | 59 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| PAC | none | C_fully_group_safe | 2 | 83% / 86% / 31% / 83% | not run | 59 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| Ridge | none | grouped_components | 42 | 82% / 85% / 30% / 88% | not run | 43 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| Ridge | none | historical_comparison | 42 | 82% / 85% / 30% / 88% | not run | 43 sec | not run | missing |  | historical split/implementation; not certified under all new fold rules; surrogate is not true LogitBoost |
| Ridge | none | A_literal_reduce_first | 42 | 82% / 85% / 30% / 88% | 79.2350% / 43.9919% / 28.5389% / 95.9412% | 43 sec | 1.9931884750001245 | ok | paper_protocol:diabetes:A_literal_reduce_first:seed42:ADASYN:none:Ridge:v2 | paper protocol - not a valid generalisation estimate |
| Ridge | none | C_fully_group_safe | 42 | 82% / 85% / 30% / 88% | not run | 43 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| Ridge | none | A_literal_reduce_first | 0 | 82% / 85% / 30% / 88% | not run | 43 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| Ridge | none | C_fully_group_safe | 0 | 82% / 85% / 30% / 88% | not run | 43 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| Ridge | none | A_literal_reduce_first | 1 | 82% / 85% / 30% / 88% | not run | 43 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| Ridge | none | C_fully_group_safe | 1 | 82% / 85% / 30% / 88% | not run | 43 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| Ridge | none | A_literal_reduce_first | 2 | 82% / 85% / 30% / 88% | not run | 43 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| Ridge | none | C_fully_group_safe | 2 | 82% / 85% / 30% / 88% | not run | 43 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| SGD | none | grouped_components | 42 | 65% / 73% / 92% / 65% | not run | 41 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| SGD | none | historical_comparison | 42 | 65% / 73% / 92% / 65% | not run | 41 sec | not run | missing |  | historical split/implementation; not certified under all new fold rules; surrogate is not true LogitBoost |
| SGD | none | A_literal_reduce_first | 42 | 65% / 73% / 92% / 65% | 69.7500% / 34.0959% / 20.9225% / 92.0588% | 41 sec | 1.2373305260000507 | ok | paper_protocol:diabetes:A_literal_reduce_first:seed42:ADASYN:none:SGD:v2 | paper protocol - not a valid generalisation estimate |
| SGD | none | C_fully_group_safe | 42 | 65% / 73% / 92% / 65% | not run | 41 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| SGD | none | A_literal_reduce_first | 0 | 65% / 73% / 92% / 65% | not run | 41 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| SGD | none | C_fully_group_safe | 0 | 65% / 73% / 92% / 65% | not run | 41 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| SGD | none | A_literal_reduce_first | 1 | 65% / 73% / 92% / 65% | not run | 41 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| SGD | none | C_fully_group_safe | 1 | 65% / 73% / 92% / 65% | not run | 41 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| SGD | none | A_literal_reduce_first | 2 | 65% / 73% / 92% / 65% | not run | 41 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| SGD | none | C_fully_group_safe | 2 | 65% / 73% / 92% / 65% | not run | 41 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| XGBoost | none | grouped_components | 42 | 88% / 90% / 43% / 88% | not run | 1 min 4 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| XGBoost | none | historical_comparison | 42 | 88% / 90% / 43% / 88% | not run | 1 min 4 sec | not run | missing |  | historical split/implementation; not certified under all new fold rules; surrogate is not true LogitBoost |
| XGBoost | none | A_literal_reduce_first | 42 | 88% / 90% / 43% / 88% | 89.3650% / 59.7235% / 44.0380% / 92.7647% | 1 min 4 sec | 1.5414035100000092 | ok | paper_protocol:diabetes:A_literal_reduce_first:seed42:ADASYN:none:XGBoost:v2 | paper protocol - not a valid generalisation estimate |
| XGBoost | none | C_fully_group_safe | 42 | 88% / 90% / 43% / 88% | not run | 1 min 4 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| XGBoost | none | A_literal_reduce_first | 0 | 88% / 90% / 43% / 88% | not run | 1 min 4 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| XGBoost | none | C_fully_group_safe | 0 | 88% / 90% / 43% / 88% | not run | 1 min 4 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| XGBoost | none | A_literal_reduce_first | 1 | 88% / 90% / 43% / 88% | not run | 1 min 4 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| XGBoost | none | C_fully_group_safe | 1 | 88% / 90% / 43% / 88% | not run | 1 min 4 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| XGBoost | none | A_literal_reduce_first | 2 | 88% / 90% / 43% / 88% | not run | 1 min 4 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| XGBoost | none | C_fully_group_safe | 2 | 88% / 90% / 43% / 88% | not run | 1 min 4 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| LogitBoost | none | grouped_components | 42 | 88% / 90% / 41% / 89% | not run | 56 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| LogitBoost | none | historical_comparison | 42 | 88% / 90% / 41% / 89% | not run | 56 sec | not run | missing |  | historical split/implementation; not certified under all new fold rules; surrogate is not true LogitBoost |
| LogitBoost | none | A_literal_reduce_first | 42 | 88% / 90% / 41% / 89% | 97.0250% / 80.0803% / 92.9293% / 70.3529% | 56 sec | 106.08630341999992 | ok | paper_protocol:diabetes:A_literal_reduce_first:seed42:ADASYN:none:LogitBoost_surrogate:v2 | paper protocol - not a valid generalisation estimate |
| LogitBoost | none | C_fully_group_safe | 42 | 88% / 90% / 41% / 89% | not run | 56 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| LogitBoost | none | A_literal_reduce_first | 0 | 88% / 90% / 41% / 89% | not run | 56 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| LogitBoost | none | C_fully_group_safe | 0 | 88% / 90% / 41% / 89% | not run | 56 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| LogitBoost | none | A_literal_reduce_first | 1 | 88% / 90% / 41% / 89% | not run | 56 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| LogitBoost | none | C_fully_group_safe | 1 | 88% / 90% / 41% / 89% | not run | 56 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| LogitBoost | none | A_literal_reduce_first | 2 | 88% / 90% / 41% / 89% | not run | 56 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| LogitBoost | none | C_fully_group_safe | 2 | 88% / 90% / 41% / 89% | not run | 56 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| PaRSEL | none | grouped_components | 42 | 97% / 80% / 98% / 67% | not run | 1 min 18 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ; our primary comparison uses labelled surrogate meta-learner |
| PaRSEL | none | grouped_true_meta | 42 | 97% / 80% / 98% / 67% | not run | 1 min 18 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ; our primary comparison uses true LogitBoost meta-learner |
| PaRSEL | none | historical_comparison | 42 | 97% / 80% / 98% / 67% | not run | 1 min 18 sec | not run | missing |  | historical split/implementation; not certified under all new fold rules; surrogate is not true LogitBoost |
| PaRSEL | none | A_literal_reduce_first | 42 | 97% / 80% / 98% / 67% | 96.9500% / 79.4336% / 93.0490% / 69.2941% | 1 min 18 sec | 108.29543318200012 | ok | paper_protocol:diabetes:A_literal_reduce_first:seed42:ADASYN:none:PaRSEL:v2 | paper protocol - not a valid generalisation estimate |
| PaRSEL | none | C_fully_group_safe | 42 | 97% / 80% / 98% / 67% | not run | 1 min 18 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| PaRSEL | none | A_literal_reduce_first | 0 | 97% / 80% / 98% / 67% | not run | 1 min 18 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| PaRSEL | none | C_fully_group_safe | 0 | 97% / 80% / 98% / 67% | not run | 1 min 18 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| PaRSEL | none | A_literal_reduce_first | 1 | 97% / 80% / 98% / 67% | not run | 1 min 18 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| PaRSEL | none | C_fully_group_safe | 1 | 97% / 80% / 98% / 67% | not run | 1 min 18 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| PaRSEL | none | A_literal_reduce_first | 2 | 97% / 80% / 98% / 67% | not run | 1 min 18 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| PaRSEL | none | C_fully_group_safe | 2 | 97% / 80% / 98% / 67% | not run | 1 min 18 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| PAC | RFE | grouped_components | 42 | 83% / 86% / 31% / 83% | not run | 39 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| PAC | RFE | historical_comparison | 42 | 83% / 86% / 31% / 83% | not run | 39 sec | not run | missing |  | historical split/implementation; not certified under all new fold rules; surrogate is not true LogitBoost |
| PAC | RFE | A_literal_reduce_first | 42 | 83% / 86% / 31% / 83% | 77.0800% / 41.6794% / 26.5909% / 96.3529% | 39 sec | 17.88926856499984 | ok | paper_protocol:diabetes:A_literal_reduce_first:seed42:ADASYN:RFE:PAC:v2 | paper protocol - not a valid generalisation estimate |
| PAC | RFE | C_fully_group_safe | 42 | 83% / 86% / 31% / 83% | not run | 39 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| PAC | RFE | A_literal_reduce_first | 0 | 83% / 86% / 31% / 83% | not run | 39 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| PAC | RFE | C_fully_group_safe | 0 | 83% / 86% / 31% / 83% | not run | 39 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| PAC | RFE | A_literal_reduce_first | 1 | 83% / 86% / 31% / 83% | not run | 39 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| PAC | RFE | C_fully_group_safe | 1 | 83% / 86% / 31% / 83% | not run | 39 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| PAC | RFE | A_literal_reduce_first | 2 | 83% / 86% / 31% / 83% | not run | 39 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| PAC | RFE | C_fully_group_safe | 2 | 83% / 86% / 31% / 83% | not run | 39 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| Ridge | RFE | grouped_components | 42 | 81% / 85% / 30% / 88% | not run | 10 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| Ridge | RFE | historical_comparison | 42 | 81% / 85% / 30% / 88% | not run | 10 sec | not run | missing |  | historical split/implementation; not certified under all new fold rules; surrogate is not true LogitBoost |
| Ridge | RFE | A_literal_reduce_first | 42 | 81% / 85% / 30% / 88% | 76.2750% / 40.9164% / 25.9517% / 96.6471% | 10 sec | 17.848583636000058 | ok | paper_protocol:diabetes:A_literal_reduce_first:seed42:ADASYN:RFE:Ridge:v2 | paper protocol - not a valid generalisation estimate |
| Ridge | RFE | C_fully_group_safe | 42 | 81% / 85% / 30% / 88% | not run | 10 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| Ridge | RFE | A_literal_reduce_first | 0 | 81% / 85% / 30% / 88% | not run | 10 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| Ridge | RFE | C_fully_group_safe | 0 | 81% / 85% / 30% / 88% | not run | 10 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| Ridge | RFE | A_literal_reduce_first | 1 | 81% / 85% / 30% / 88% | not run | 10 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| Ridge | RFE | C_fully_group_safe | 1 | 81% / 85% / 30% / 88% | not run | 10 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| Ridge | RFE | A_literal_reduce_first | 2 | 81% / 85% / 30% / 88% | not run | 10 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| Ridge | RFE | C_fully_group_safe | 2 | 81% / 85% / 30% / 88% | not run | 10 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| SGD | RFE | grouped_components | 42 | 92% / 92% / 93% / 92% | not run | 56 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| SGD | RFE | historical_comparison | 42 | 92% / 92% / 93% / 92% | not run | 56 sec | not run | missing |  | historical split/implementation; not certified under all new fold rules; surrogate is not true LogitBoost |
| SGD | RFE | A_literal_reduce_first | 42 | 92% / 92% / 93% / 92% | 81.7400% / 39.4362% / 27.4596% / 69.9412% | 56 sec | 17.658730029000253 | ok | paper_protocol:diabetes:A_literal_reduce_first:seed42:ADASYN:RFE:SGD:v2 | paper protocol - not a valid generalisation estimate |
| SGD | RFE | C_fully_group_safe | 42 | 92% / 92% / 93% / 92% | not run | 56 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| SGD | RFE | A_literal_reduce_first | 0 | 92% / 92% / 93% / 92% | not run | 56 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| SGD | RFE | C_fully_group_safe | 0 | 92% / 92% / 93% / 92% | not run | 56 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| SGD | RFE | A_literal_reduce_first | 1 | 92% / 92% / 93% / 92% | not run | 56 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| SGD | RFE | C_fully_group_safe | 1 | 92% / 92% / 93% / 92% | not run | 56 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| SGD | RFE | A_literal_reduce_first | 2 | 92% / 92% / 93% / 92% | not run | 56 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| SGD | RFE | C_fully_group_safe | 2 | 92% / 92% / 93% / 92% | not run | 56 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| XGBoost | RFE | grouped_components | 42 | 88% / 90% / 43% / 88% | not run | 56 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| XGBoost | RFE | historical_comparison | 42 | 88% / 90% / 43% / 88% | not run | 56 sec | not run | missing |  | historical split/implementation; not certified under all new fold rules; surrogate is not true LogitBoost |
| XGBoost | RFE | A_literal_reduce_first | 42 | 88% / 90% / 43% / 88% | 85.4500% / 52.8210% / 36.4593% / 95.8235% | 56 sec | 17.771104298999944 | ok | paper_protocol:diabetes:A_literal_reduce_first:seed42:ADASYN:RFE:XGBoost:v2 | paper protocol - not a valid generalisation estimate |
| XGBoost | RFE | C_fully_group_safe | 42 | 88% / 90% / 43% / 88% | not run | 56 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| XGBoost | RFE | A_literal_reduce_first | 0 | 88% / 90% / 43% / 88% | not run | 56 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| XGBoost | RFE | C_fully_group_safe | 0 | 88% / 90% / 43% / 88% | not run | 56 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| XGBoost | RFE | A_literal_reduce_first | 1 | 88% / 90% / 43% / 88% | not run | 56 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| XGBoost | RFE | C_fully_group_safe | 1 | 88% / 90% / 43% / 88% | not run | 56 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| XGBoost | RFE | A_literal_reduce_first | 2 | 88% / 90% / 43% / 88% | not run | 56 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| XGBoost | RFE | C_fully_group_safe | 2 | 88% / 90% / 43% / 88% | not run | 56 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| LogitBoost | RFE | grouped_components | 42 | 88% / 90% / 41% / 90% | not run | 52 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| LogitBoost | RFE | historical_comparison | 42 | 88% / 90% / 41% / 90% | not run | 52 sec | not run | missing |  | historical split/implementation; not certified under all new fold rules; surrogate is not true LogitBoost |
| LogitBoost | RFE | A_literal_reduce_first | 42 | 88% / 90% / 41% / 90% | 96.5250% / 77.9295% / 84.6791% / 72.1765% | 52 sec | 95.4415020839997 | ok | paper_protocol:diabetes:A_literal_reduce_first:seed42:ADASYN:RFE:LogitBoost_surrogate:v2 | paper protocol - not a valid generalisation estimate |
| LogitBoost | RFE | C_fully_group_safe | 42 | 88% / 90% / 41% / 90% | not run | 52 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| LogitBoost | RFE | A_literal_reduce_first | 0 | 88% / 90% / 41% / 90% | not run | 52 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| LogitBoost | RFE | C_fully_group_safe | 0 | 88% / 90% / 41% / 90% | not run | 52 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| LogitBoost | RFE | A_literal_reduce_first | 1 | 88% / 90% / 41% / 90% | not run | 52 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| LogitBoost | RFE | C_fully_group_safe | 1 | 88% / 90% / 41% / 90% | not run | 52 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| LogitBoost | RFE | A_literal_reduce_first | 2 | 88% / 90% / 41% / 90% | not run | 52 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| LogitBoost | RFE | C_fully_group_safe | 2 | 88% / 90% / 41% / 90% | not run | 52 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| PaRSEL | RFE | grouped_components | 42 | 96% / 78% / 78% / 77% | not run | 1 min 8 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ; our primary comparison uses labelled surrogate meta-learner |
| PaRSEL | RFE | grouped_true_meta | 42 | 96% / 78% / 78% / 77% | not run | 1 min 8 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ; our primary comparison uses true LogitBoost meta-learner |
| PaRSEL | RFE | historical_comparison | 42 | 96% / 78% / 78% / 77% | not run | 1 min 8 sec | not run | missing |  | historical split/implementation; not certified under all new fold rules; surrogate is not true LogitBoost |
| PaRSEL | RFE | A_literal_reduce_first | 42 | 96% / 78% / 78% / 77% | 96.7650% / 78.8216% / 88.8561% / 70.8235% | 1 min 8 sec | 109.17803367799979 | ok | paper_protocol:diabetes:A_literal_reduce_first:seed42:ADASYN:RFE:PaRSEL:v2 | paper protocol - not a valid generalisation estimate |
| PaRSEL | RFE | C_fully_group_safe | 42 | 96% / 78% / 78% / 77% | not run | 1 min 8 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| PaRSEL | RFE | A_literal_reduce_first | 0 | 96% / 78% / 78% / 77% | not run | 1 min 8 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| PaRSEL | RFE | C_fully_group_safe | 0 | 96% / 78% / 78% / 77% | not run | 1 min 8 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| PaRSEL | RFE | A_literal_reduce_first | 1 | 96% / 78% / 78% / 77% | not run | 1 min 8 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| PaRSEL | RFE | C_fully_group_safe | 1 | 96% / 78% / 78% / 77% | not run | 1 min 8 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| PaRSEL | RFE | A_literal_reduce_first | 2 | 96% / 78% / 78% / 77% | not run | 1 min 8 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| PaRSEL | RFE | C_fully_group_safe | 2 | 96% / 78% / 78% / 77% | not run | 1 min 8 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| PAC | LDA | grouped_components | 42 | 84% / 86% / 33% / 84% | not run | 7 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| PAC | LDA | historical_comparison | 42 | 84% / 86% / 33% / 84% | 80.1410% / 44.1821% / 29.0251% / 92.4706% | 7 sec | 0.39655191600013495 | ok | phase1:paper_faithful:ADASYN:LDA:PAC:42 | historical split/implementation; not certified under all new fold rules; surrogate is not true LogitBoost |
| PAC | LDA | A_literal_reduce_first | 42 | 84% / 86% / 33% / 84% | 79.4650% / 43.4842% / 28.3815% / 92.9412% | 7 sec | 0.699218170000222 | ok | paper_protocol:diabetes:A_literal_reduce_first:seed42:ADASYN:LDA:PAC:v2 | paper protocol - not a valid generalisation estimate |
| PAC | LDA | C_fully_group_safe | 42 | 84% / 86% / 33% / 84% | not run | 7 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| PAC | LDA | A_literal_reduce_first | 0 | 84% / 86% / 33% / 84% | not run | 7 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| PAC | LDA | C_fully_group_safe | 0 | 84% / 86% / 33% / 84% | not run | 7 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| PAC | LDA | A_literal_reduce_first | 1 | 84% / 86% / 33% / 84% | not run | 7 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| PAC | LDA | C_fully_group_safe | 1 | 84% / 86% / 33% / 84% | not run | 7 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| PAC | LDA | A_literal_reduce_first | 2 | 84% / 86% / 33% / 84% | not run | 7 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| PAC | LDA | C_fully_group_safe | 2 | 84% / 86% / 33% / 84% | not run | 7 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| Ridge | LDA | grouped_components | 42 | 87% / 89% / 39% / 81% | not run | 5 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| Ridge | LDA | historical_comparison | 42 | 87% / 89% / 39% / 81% | 81.0359% / 45.1958% / 29.9559% / 92.0000% | 5 sec | 0.6413095120001344 | ok | phase1:paper_faithful:ADASYN:LDA:Ridge:42 | historical split/implementation; not certified under all new fold rules; surrogate is not true LogitBoost |
| Ridge | LDA | A_literal_reduce_first | 42 | 87% / 89% / 39% / 81% | 80.5650% / 44.7005% / 29.4802% / 92.4118% | 5 sec | 0.7538569729999836 | ok | paper_protocol:diabetes:A_literal_reduce_first:seed42:ADASYN:LDA:Ridge:v2 | paper protocol - not a valid generalisation estimate |
| Ridge | LDA | C_fully_group_safe | 42 | 87% / 89% / 39% / 81% | not run | 5 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| Ridge | LDA | A_literal_reduce_first | 0 | 87% / 89% / 39% / 81% | not run | 5 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| Ridge | LDA | C_fully_group_safe | 0 | 87% / 89% / 39% / 81% | not run | 5 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| Ridge | LDA | A_literal_reduce_first | 1 | 87% / 89% / 39% / 81% | not run | 5 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| Ridge | LDA | C_fully_group_safe | 1 | 87% / 89% / 39% / 81% | not run | 5 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| Ridge | LDA | A_literal_reduce_first | 2 | 87% / 89% / 39% / 81% | not run | 5 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| Ridge | LDA | C_fully_group_safe | 2 | 87% / 89% / 39% / 81% | not run | 5 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| SGD | LDA | grouped_components | 42 | 88% / 90% / 93% / 88% | not run | 14 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| SGD | LDA | historical_comparison | 42 | 88% / 90% / 93% / 88% | 66.1317% / 33.0103% / 19.8407% / 98.1765% | 14 sec | 0.3623431280002478 | ok | phase1:paper_faithful:ADASYN:LDA:SGD:42 | historical split/implementation; not certified under all new fold rules; surrogate is not true LogitBoost |
| SGD | LDA | A_literal_reduce_first | 42 | 88% / 90% / 93% / 88% | 69.0300% / 34.8959% / 21.2439% / 97.6471% | 14 sec | 0.5864046520000556 | ok | paper_protocol:diabetes:A_literal_reduce_first:seed42:ADASYN:LDA:SGD:v2 | paper protocol - not a valid generalisation estimate |
| SGD | LDA | C_fully_group_safe | 42 | 88% / 90% / 93% / 88% | not run | 14 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| SGD | LDA | A_literal_reduce_first | 0 | 88% / 90% / 93% / 88% | not run | 14 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| SGD | LDA | C_fully_group_safe | 0 | 88% / 90% / 93% / 88% | not run | 14 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| SGD | LDA | A_literal_reduce_first | 1 | 88% / 90% / 93% / 88% | not run | 14 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| SGD | LDA | C_fully_group_safe | 1 | 88% / 90% / 93% / 88% | not run | 14 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| SGD | LDA | A_literal_reduce_first | 2 | 88% / 90% / 93% / 88% | not run | 14 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| SGD | LDA | C_fully_group_safe | 2 | 88% / 90% / 93% / 88% | not run | 14 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| XGBoost | LDA | grouped_components | 42 | 92% / 90% / 99% / 18% | not run | 13 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| XGBoost | LDA | historical_comparison | 42 | 92% / 90% / 99% / 18% | 77.9961% / 42.0692% / 27.0985% / 94.0000% | 13 sec | 0.6978102809998745 | ok | phase1:paper_faithful:ADASYN:LDA:XGBoost:42 | historical split/implementation; not certified under all new fold rules; surrogate is not true LogitBoost |
| XGBoost | LDA | A_literal_reduce_first | 42 | 92% / 90% / 99% / 18% | 77.2450% / 41.2091% / 26.4029% / 93.8235% | 13 sec | 0.87986501999967 | ok | paper_protocol:diabetes:A_literal_reduce_first:seed42:ADASYN:LDA:XGBoost:v2 | paper protocol - not a valid generalisation estimate |
| XGBoost | LDA | C_fully_group_safe | 42 | 92% / 90% / 99% / 18% | not run | 13 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| XGBoost | LDA | A_literal_reduce_first | 0 | 92% / 90% / 99% / 18% | not run | 13 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| XGBoost | LDA | C_fully_group_safe | 0 | 92% / 90% / 99% / 18% | not run | 13 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| XGBoost | LDA | A_literal_reduce_first | 1 | 92% / 90% / 99% / 18% | not run | 13 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| XGBoost | LDA | C_fully_group_safe | 1 | 92% / 90% / 99% / 18% | not run | 13 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| XGBoost | LDA | A_literal_reduce_first | 2 | 92% / 90% / 99% / 18% | not run | 13 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| XGBoost | LDA | C_fully_group_safe | 2 | 92% / 90% / 99% / 18% | not run | 13 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| LogitBoost | LDA | grouped_components | 42 | 92% / 91% / 99% / 17% | not run | 9 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| LogitBoost | LDA | historical_comparison | 42 | 92% / 91% / 99% / 17% | 80.4210% / 43.9611% / 29.0469% / 90.3529% | 9 sec | 80.72518340600027 | ok | phase1:paper_faithful:ADASYN:LDA:LogitBoost_surrogate:42 | historical split/implementation; not certified under all new fold rules; surrogate is not true LogitBoost |
| LogitBoost | LDA | A_literal_reduce_first | 42 | 92% / 91% / 99% / 17% | 80.0750% / 43.7385% / 28.7758% / 91.1176% | 9 sec | 45.593578628999694 | ok | paper_protocol:diabetes:A_literal_reduce_first:seed42:ADASYN:LDA:LogitBoost_surrogate:v2 | paper protocol - not a valid generalisation estimate |
| LogitBoost | LDA | C_fully_group_safe | 42 | 92% / 91% / 99% / 17% | not run | 9 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| LogitBoost | LDA | A_literal_reduce_first | 0 | 92% / 91% / 99% / 17% | not run | 9 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| LogitBoost | LDA | C_fully_group_safe | 0 | 92% / 91% / 99% / 17% | not run | 9 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| LogitBoost | LDA | A_literal_reduce_first | 1 | 92% / 91% / 99% / 17% | not run | 9 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| LogitBoost | LDA | C_fully_group_safe | 1 | 92% / 91% / 99% / 17% | not run | 9 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| LogitBoost | LDA | A_literal_reduce_first | 2 | 92% / 91% / 99% / 17% | not run | 9 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| LogitBoost | LDA | C_fully_group_safe | 2 | 92% / 91% / 99% / 17% | not run | 9 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| PaRSEL | LDA | grouped_components | 42 | 97% / 80% / 98% / 66% | not run | 1 min 5 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ; our primary comparison uses labelled surrogate meta-learner |
| PaRSEL | LDA | grouped_true_meta | 42 | 97% / 80% / 98% / 66% | not run | 1 min 5 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ; our primary comparison uses true LogitBoost meta-learner |
| PaRSEL | LDA | historical_comparison | 42 | 97% / 80% / 98% / 66% | 92.6654% / 58.1216% / 56.4615% / 59.8824% | 1 min 5 sec | 112.97640855399959 | ok | phase1:paper_faithful:ADASYN:LDA:PaRSEL:42 | historical split/implementation; not certified under all new fold rules; surrogate is not true LogitBoost |
| PaRSEL | LDA | A_literal_reduce_first | 42 | 97% / 80% / 98% / 66% | 94.5850% / 65.6081% / 71.2905% / 60.7647% | 1 min 5 sec | 78.05688708599973 | ok | paper_protocol:diabetes:A_literal_reduce_first:seed42:ADASYN:LDA:PaRSEL:v2 | paper protocol - not a valid generalisation estimate |
| PaRSEL | LDA | C_fully_group_safe | 42 | 97% / 80% / 98% / 66% | not run | 1 min 5 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| PaRSEL | LDA | A_literal_reduce_first | 0 | 97% / 80% / 98% / 66% | not run | 1 min 5 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| PaRSEL | LDA | C_fully_group_safe | 0 | 97% / 80% / 98% / 66% | not run | 1 min 5 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| PaRSEL | LDA | A_literal_reduce_first | 1 | 97% / 80% / 98% / 66% | not run | 1 min 5 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| PaRSEL | LDA | C_fully_group_safe | 1 | 97% / 80% / 98% / 66% | not run | 1 min 5 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| PaRSEL | LDA | A_literal_reduce_first | 2 | 97% / 80% / 98% / 66% | not run | 1 min 5 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| PaRSEL | LDA | C_fully_group_safe | 2 | 97% / 80% / 98% / 66% | not run | 1 min 5 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| PAC | FA | grouped_components | 42 | 50% / 34% / 0% / 50% | not run | 14 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| PAC | FA | historical_comparison | 42 | 50% / 34% / 0% / 50% | not run | 14 sec | not run | missing |  | historical split/implementation; not certified under all new fold rules; surrogate is not true LogitBoost |
| PAC | FA | A_literal_reduce_first | 42 | 50% / 34% / 0% / 50% | not run | 14 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| PAC | FA | C_fully_group_safe | 42 | 50% / 34% / 0% / 50% | not run | 14 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| PAC | FA | A_literal_reduce_first | 0 | 50% / 34% / 0% / 50% | not run | 14 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| PAC | FA | C_fully_group_safe | 0 | 50% / 34% / 0% / 50% | not run | 14 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| PAC | FA | A_literal_reduce_first | 1 | 50% / 34% / 0% / 50% | not run | 14 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| PAC | FA | C_fully_group_safe | 1 | 50% / 34% / 0% / 50% | not run | 14 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| PAC | FA | A_literal_reduce_first | 2 | 50% / 34% / 0% / 50% | not run | 14 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| PAC | FA | C_fully_group_safe | 2 | 50% / 34% / 0% / 50% | not run | 14 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| Ridge | FA | grouped_components | 42 | 50% / 33% / 0% / 0% | not run | 24 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| Ridge | FA | historical_comparison | 42 | 50% / 33% / 0% / 0% | not run | 24 sec | not run | missing |  | historical split/implementation; not certified under all new fold rules; surrogate is not true LogitBoost |
| Ridge | FA | A_literal_reduce_first | 42 | 50% / 33% / 0% / 0% | not run | 24 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| Ridge | FA | C_fully_group_safe | 42 | 50% / 33% / 0% / 0% | not run | 24 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| Ridge | FA | A_literal_reduce_first | 0 | 50% / 33% / 0% / 0% | not run | 24 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| Ridge | FA | C_fully_group_safe | 0 | 50% / 33% / 0% / 0% | not run | 24 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| Ridge | FA | A_literal_reduce_first | 1 | 50% / 33% / 0% / 0% | not run | 24 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| Ridge | FA | C_fully_group_safe | 1 | 50% / 33% / 0% / 0% | not run | 24 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| Ridge | FA | A_literal_reduce_first | 2 | 50% / 33% / 0% / 0% | not run | 24 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| Ridge | FA | C_fully_group_safe | 2 | 50% / 33% / 0% / 0% | not run | 24 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| SGD | FA | grouped_components | 42 | 50% / 33% / 25% / 50% | not run | 14 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| SGD | FA | historical_comparison | 42 | 50% / 33% / 25% / 50% | not run | 14 sec | not run | missing |  | historical split/implementation; not certified under all new fold rules; surrogate is not true LogitBoost |
| SGD | FA | A_literal_reduce_first | 42 | 50% / 33% / 25% / 50% | not run | 14 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| SGD | FA | C_fully_group_safe | 42 | 50% / 33% / 25% / 50% | not run | 14 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| SGD | FA | A_literal_reduce_first | 0 | 50% / 33% / 25% / 50% | not run | 14 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| SGD | FA | C_fully_group_safe | 0 | 50% / 33% / 25% / 50% | not run | 14 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| SGD | FA | A_literal_reduce_first | 1 | 50% / 33% / 25% / 50% | not run | 14 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| SGD | FA | C_fully_group_safe | 1 | 50% / 33% / 25% / 50% | not run | 14 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| SGD | FA | A_literal_reduce_first | 2 | 50% / 33% / 25% / 50% | not run | 14 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| SGD | FA | C_fully_group_safe | 2 | 50% / 33% / 25% / 50% | not run | 14 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| XGBoost | FA | grouped_components | 42 | 49% / 33% / 0% / 0% | not run | 15 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| XGBoost | FA | historical_comparison | 42 | 49% / 33% / 0% / 0% | not run | 15 sec | not run | missing |  | historical split/implementation; not certified under all new fold rules; surrogate is not true LogitBoost |
| XGBoost | FA | A_literal_reduce_first | 42 | 49% / 33% / 0% / 0% | not run | 15 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| XGBoost | FA | C_fully_group_safe | 42 | 49% / 33% / 0% / 0% | not run | 15 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| XGBoost | FA | A_literal_reduce_first | 0 | 49% / 33% / 0% / 0% | not run | 15 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| XGBoost | FA | C_fully_group_safe | 0 | 49% / 33% / 0% / 0% | not run | 15 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| XGBoost | FA | A_literal_reduce_first | 1 | 49% / 33% / 0% / 0% | not run | 15 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| XGBoost | FA | C_fully_group_safe | 1 | 49% / 33% / 0% / 0% | not run | 15 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| XGBoost | FA | A_literal_reduce_first | 2 | 49% / 33% / 0% / 0% | not run | 15 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| XGBoost | FA | C_fully_group_safe | 2 | 49% / 33% / 0% / 0% | not run | 15 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| LogitBoost | FA | grouped_components | 42 | 49% / 33% / 0% / 0% | not run | 60 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| LogitBoost | FA | historical_comparison | 42 | 49% / 33% / 0% / 0% | not run | 60 sec | not run | missing |  | historical split/implementation; not certified under all new fold rules; surrogate is not true LogitBoost |
| LogitBoost | FA | A_literal_reduce_first | 42 | 49% / 33% / 0% / 0% | not run | 60 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| LogitBoost | FA | C_fully_group_safe | 42 | 49% / 33% / 0% / 0% | not run | 60 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| LogitBoost | FA | A_literal_reduce_first | 0 | 49% / 33% / 0% / 0% | not run | 60 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| LogitBoost | FA | C_fully_group_safe | 0 | 49% / 33% / 0% / 0% | not run | 60 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| LogitBoost | FA | A_literal_reduce_first | 1 | 49% / 33% / 0% / 0% | not run | 60 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| LogitBoost | FA | C_fully_group_safe | 1 | 49% / 33% / 0% / 0% | not run | 60 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| LogitBoost | FA | A_literal_reduce_first | 2 | 49% / 33% / 0% / 0% | not run | 60 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| LogitBoost | FA | C_fully_group_safe | 2 | 49% / 33% / 0% / 0% | not run | 60 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| PaRSEL | FA | grouped_components | 42 | 50% / 10% / 0% / 0% | not run | 19 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ; our primary comparison uses labelled surrogate meta-learner |
| PaRSEL | FA | grouped_true_meta | 42 | 50% / 10% / 0% / 0% | not run | 19 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ; our primary comparison uses true LogitBoost meta-learner |
| PaRSEL | FA | historical_comparison | 42 | 50% / 10% / 0% / 0% | not run | 19 sec | not run | missing |  | historical split/implementation; not certified under all new fold rules; surrogate is not true LogitBoost |
| PaRSEL | FA | A_literal_reduce_first | 42 | 50% / 10% / 0% / 0% | not run | 19 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| PaRSEL | FA | C_fully_group_safe | 42 | 50% / 10% / 0% / 0% | not run | 19 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| PaRSEL | FA | A_literal_reduce_first | 0 | 50% / 10% / 0% / 0% | not run | 19 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| PaRSEL | FA | C_fully_group_safe | 0 | 50% / 10% / 0% / 0% | not run | 19 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| PaRSEL | FA | A_literal_reduce_first | 1 | 50% / 10% / 0% / 0% | not run | 19 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| PaRSEL | FA | C_fully_group_safe | 1 | 50% / 10% / 0% / 0% | not run | 19 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| PaRSEL | FA | A_literal_reduce_first | 2 | 50% / 10% / 0% / 0% | not run | 19 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| PaRSEL | FA | C_fully_group_safe | 2 | 50% / 10% / 0% / 0% | not run | 19 sec | not run | missing |  | corrected grouped C; requires valid provenance |
