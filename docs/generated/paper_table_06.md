# Paper Table 6: evidence comparison

Values: accuracy / F1 / precision / recall. Our F1 is binary; the paper's averaging conventions are not fully specified. Paper times are raw printed strings; our fit timers and hardware differ.

| Model | Reducer | Variant | Seed | Paper (%) | Ours (%) | Paper time | Our seconds | Status | Run key | Note |
|---|---|---|---:|---|---|---|---|---|---|---|
| PAC | none | grouped_components | 42 | 89% / 90% / 41% / 89% | not run | 49 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| PAC | none | historical_comparison | 42 | 89% / 90% / 41% / 89% | 88.0256% / 55.6070% / 40.5954% / 88.2353% | 49 sec | 0.5962007269999958 | ok | phase1:paper_faithful:ROS:none:PAC:42 | historical split/implementation; not certified under all new fold rules; surrogate is not true LogitBoost |
| PAC | none | A_literal_reduce_first | 42 | 89% / 90% / 41% / 89% | 88.0900% / 56.1810% / 40.8726% / 89.8235% | 49 sec | 0.6659127210000406 | ok | paper_protocol:diabetes:A_literal_reduce_first:seed42:ROS:none:PAC:v2 | paper protocol - not a valid generalisation estimate |
| PAC | none | C_fully_group_safe | 42 | 89% / 90% / 41% / 89% | not run | 49 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| PAC | none | A_literal_reduce_first | 0 | 89% / 90% / 41% / 89% | not run | 49 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| PAC | none | C_fully_group_safe | 0 | 89% / 90% / 41% / 89% | not run | 49 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| PAC | none | A_literal_reduce_first | 1 | 89% / 90% / 41% / 89% | not run | 49 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| PAC | none | C_fully_group_safe | 1 | 89% / 90% / 41% / 89% | not run | 49 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| PAC | none | A_literal_reduce_first | 2 | 89% / 90% / 41% / 89% | not run | 49 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| PAC | none | C_fully_group_safe | 2 | 89% / 90% / 41% / 89% | not run | 49 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| Ridge | none | grouped_components | 42 | 87% / 89% / 39% / 86% | not run | 53 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| Ridge | none | historical_comparison | 42 | 87% / 89% / 39% / 86% | 88.3956% / 56.1331% / 41.3534% / 87.3529% | 53 sec | 1.2124267270000928 | ok | phase1:paper_faithful:ROS:none:Ridge:42 | historical split/implementation; not certified under all new fold rules; surrogate is not true LogitBoost |
| Ridge | none | A_literal_reduce_first | 42 | 87% / 89% / 39% / 86% | 88.4550% / 56.8169% / 41.6507% / 89.3529% | 53 sec | 1.0819086909998532 | ok | paper_protocol:diabetes:A_literal_reduce_first:seed42:ROS:none:Ridge:v2 | paper protocol - not a valid generalisation estimate |
| Ridge | none | C_fully_group_safe | 42 | 87% / 89% / 39% / 86% | not run | 53 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| Ridge | none | A_literal_reduce_first | 0 | 87% / 89% / 39% / 86% | not run | 53 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| Ridge | none | C_fully_group_safe | 0 | 87% / 89% / 39% / 86% | not run | 53 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| Ridge | none | A_literal_reduce_first | 1 | 87% / 89% / 39% / 86% | not run | 53 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| Ridge | none | C_fully_group_safe | 1 | 87% / 89% / 39% / 86% | not run | 53 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| Ridge | none | A_literal_reduce_first | 2 | 87% / 89% / 39% / 86% | not run | 53 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| Ridge | none | C_fully_group_safe | 2 | 87% / 89% / 39% / 86% | not run | 53 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| SGD | none | grouped_components | 42 | 86% / 88% / 93% / 86% | not run | 32 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| SGD | none | historical_comparison | 42 | 86% / 88% / 93% / 86% | 85.2157% / 50.4939% / 35.2914% / 88.7059% | 32 sec | 0.2790232500001366 | ok | phase1:paper_faithful:ROS:none:SGD:42 | historical split/implementation; not certified under all new fold rules; surrogate is not true LogitBoost |
| SGD | none | A_literal_reduce_first | 42 | 86% / 88% / 93% / 86% | 93.1600% / 51.6608% / 64.6903% / 43.0000% | 32 sec | 0.5759809119999773 | ok | paper_protocol:diabetes:A_literal_reduce_first:seed42:ROS:none:SGD:v2 | paper protocol - not a valid generalisation estimate |
| SGD | none | C_fully_group_safe | 42 | 86% / 88% / 93% / 86% | not run | 32 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| SGD | none | A_literal_reduce_first | 0 | 86% / 88% / 93% / 86% | not run | 32 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| SGD | none | C_fully_group_safe | 0 | 86% / 88% / 93% / 86% | not run | 32 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| SGD | none | A_literal_reduce_first | 1 | 86% / 88% / 93% / 86% | not run | 32 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| SGD | none | C_fully_group_safe | 1 | 86% / 88% / 93% / 86% | not run | 32 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| SGD | none | A_literal_reduce_first | 2 | 86% / 88% / 93% / 86% | not run | 32 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| SGD | none | C_fully_group_safe | 2 | 86% / 88% / 93% / 86% | not run | 32 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| XGBoost | none | grouped_components | 42 | 92% / 93% / 52% / 88% | not run | 1 min | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| XGBoost | none | historical_comparison | 42 | 92% / 93% / 52% / 88% | 90.7455% / 62.4162% / 47.6589% / 90.4118% | 1 min | 0.6201976479997029 | ok | phase1:paper_faithful:ROS:none:XGBoost:42 | historical split/implementation; not certified under all new fold rules; surrogate is not true LogitBoost |
| XGBoost | none | A_literal_reduce_first | 42 | 92% / 93% / 52% / 88% | 90.7400% / 62.7514% / 47.6773% / 91.7647% | 1 min | 0.7639594699999179 | ok | paper_protocol:diabetes:A_literal_reduce_first:seed42:ROS:none:XGBoost:v2 | paper protocol - not a valid generalisation estimate |
| XGBoost | none | C_fully_group_safe | 42 | 92% / 93% / 52% / 88% | not run | 1 min | not run | missing |  | corrected grouped C; requires valid provenance |
| XGBoost | none | A_literal_reduce_first | 0 | 92% / 93% / 52% / 88% | not run | 1 min | not run | missing |  | paper protocol - not a valid generalisation estimate |
| XGBoost | none | C_fully_group_safe | 0 | 92% / 93% / 52% / 88% | not run | 1 min | not run | missing |  | corrected grouped C; requires valid provenance |
| XGBoost | none | A_literal_reduce_first | 1 | 92% / 93% / 52% / 88% | not run | 1 min | not run | missing |  | paper protocol - not a valid generalisation estimate |
| XGBoost | none | C_fully_group_safe | 1 | 92% / 93% / 52% / 88% | not run | 1 min | not run | missing |  | corrected grouped C; requires valid provenance |
| XGBoost | none | A_literal_reduce_first | 2 | 92% / 93% / 52% / 88% | not run | 1 min | not run | missing |  | paper protocol - not a valid generalisation estimate |
| XGBoost | none | C_fully_group_safe | 2 | 92% / 93% / 52% / 88% | not run | 1 min | not run | missing |  | corrected grouped C; requires valid provenance |
| LogitBoost | none | grouped_components | 42 | 91% / 92% / 50% / 90% | not run | 37 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| LogitBoost | none | historical_comparison | 42 | 91% / 92% / 50% / 90% | 93.0853% / 67.8297% / 56.0985% / 85.7647% | 37 sec | 136.00121888400008 | ok | phase1:paper_faithful:ROS:none:LogitBoost_surrogate:42 | historical split/implementation; not certified under all new fold rules; surrogate is not true LogitBoost |
| LogitBoost | none | A_literal_reduce_first | 42 | 91% / 92% / 50% / 90% | 93.0200% / 67.9080% / 55.7358% / 86.8824% | 37 sec | 84.41421952899987 | ok | paper_protocol:diabetes:A_literal_reduce_first:seed42:ROS:none:LogitBoost_surrogate:v2 | paper protocol - not a valid generalisation estimate |
| LogitBoost | none | C_fully_group_safe | 42 | 91% / 92% / 50% / 90% | not run | 37 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| LogitBoost | none | A_literal_reduce_first | 0 | 91% / 92% / 50% / 90% | not run | 37 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| LogitBoost | none | C_fully_group_safe | 0 | 91% / 92% / 50% / 90% | not run | 37 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| LogitBoost | none | A_literal_reduce_first | 1 | 91% / 92% / 50% / 90% | not run | 37 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| LogitBoost | none | C_fully_group_safe | 1 | 91% / 92% / 50% / 90% | not run | 37 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| LogitBoost | none | A_literal_reduce_first | 2 | 91% / 92% / 50% / 90% | not run | 37 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| LogitBoost | none | C_fully_group_safe | 2 | 91% / 92% / 50% / 90% | not run | 37 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| PaRSEL | none | grouped_components | 42 | 97% / 80% / 99% / 67% | not run | 1 min 19 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ; our primary comparison uses labelled surrogate meta-learner |
| PaRSEL | none | grouped_true_meta | 42 | 97% / 80% / 99% / 67% | not run | 1 min 19 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ; our primary comparison uses true LogitBoost meta-learner |
| PaRSEL | none | historical_comparison | 42 | 97% / 80% / 99% / 67% | 95.4402% / 72.3133% / 74.7177% / 70.0588% | 1 min 19 sec | 144.81751393300055 | ok | phase1:paper_faithful:ROS:none:PaRSEL:42 | historical split/implementation; not certified under all new fold rules; surrogate is not true LogitBoost |
| PaRSEL | none | A_literal_reduce_first | 42 | 97% / 80% / 99% / 67% | 96.7850% / 78.8556% / 89.4109% / 70.5294% | 1 min 19 sec | 102.8176061470001 | ok | paper_protocol:diabetes:A_literal_reduce_first:seed42:ROS:none:PaRSEL:v2 | paper protocol - not a valid generalisation estimate |
| PaRSEL | none | C_fully_group_safe | 42 | 97% / 80% / 99% / 67% | not run | 1 min 19 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| PaRSEL | none | A_literal_reduce_first | 0 | 97% / 80% / 99% / 67% | not run | 1 min 19 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| PaRSEL | none | C_fully_group_safe | 0 | 97% / 80% / 99% / 67% | not run | 1 min 19 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| PaRSEL | none | A_literal_reduce_first | 1 | 97% / 80% / 99% / 67% | not run | 1 min 19 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| PaRSEL | none | C_fully_group_safe | 1 | 97% / 80% / 99% / 67% | not run | 1 min 19 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| PaRSEL | none | A_literal_reduce_first | 2 | 97% / 80% / 99% / 67% | not run | 1 min 19 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| PaRSEL | none | C_fully_group_safe | 2 | 97% / 80% / 99% / 67% | not run | 1 min 19 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| PAC | RFE | grouped_components | 42 | 49% / 90% / 59% / 13% | not run | 49 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| PAC | RFE | historical_comparison | 42 | 49% / 90% / 59% / 13% | not run | 49 sec | not run | missing |  | historical split/implementation; not certified under all new fold rules; surrogate is not true LogitBoost |
| PAC | RFE | A_literal_reduce_first | 42 | 49% / 90% / 59% / 13% | 86.8950% / 53.8638% / 38.4326% / 90.0000% | 49 sec | 27.84259476599982 | ok | paper_protocol:diabetes:A_literal_reduce_first:seed42:ROS:RFE:PAC:v2 | paper protocol - not a valid generalisation estimate |
| PAC | RFE | C_fully_group_safe | 42 | 49% / 90% / 59% / 13% | not run | 49 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| PAC | RFE | A_literal_reduce_first | 0 | 49% / 90% / 59% / 13% | not run | 49 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| PAC | RFE | C_fully_group_safe | 0 | 49% / 90% / 59% / 13% | not run | 49 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| PAC | RFE | A_literal_reduce_first | 1 | 49% / 90% / 59% / 13% | not run | 49 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| PAC | RFE | C_fully_group_safe | 1 | 49% / 90% / 59% / 13% | not run | 49 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| PAC | RFE | A_literal_reduce_first | 2 | 49% / 90% / 59% / 13% | not run | 49 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| PAC | RFE | C_fully_group_safe | 2 | 49% / 90% / 59% / 13% | not run | 49 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| Ridge | RFE | grouped_components | 42 | 87% / 89% / 39% / 87% | not run | 10 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| Ridge | RFE | historical_comparison | 42 | 87% / 89% / 39% / 87% | not run | 10 sec | not run | missing |  | historical split/implementation; not certified under all new fold rules; surrogate is not true LogitBoost |
| Ridge | RFE | A_literal_reduce_first | 42 | 87% / 89% / 39% / 87% | 87.3350% / 54.5487% / 39.2461% / 89.4118% | 10 sec | 27.821347115000208 | ok | paper_protocol:diabetes:A_literal_reduce_first:seed42:ROS:RFE:Ridge:v2 | paper protocol - not a valid generalisation estimate |
| Ridge | RFE | C_fully_group_safe | 42 | 87% / 89% / 39% / 87% | not run | 10 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| Ridge | RFE | A_literal_reduce_first | 0 | 87% / 89% / 39% / 87% | not run | 10 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| Ridge | RFE | C_fully_group_safe | 0 | 87% / 89% / 39% / 87% | not run | 10 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| Ridge | RFE | A_literal_reduce_first | 1 | 87% / 89% / 39% / 87% | not run | 10 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| Ridge | RFE | C_fully_group_safe | 1 | 87% / 89% / 39% / 87% | not run | 10 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| Ridge | RFE | A_literal_reduce_first | 2 | 87% / 89% / 39% / 87% | not run | 10 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| Ridge | RFE | C_fully_group_safe | 2 | 87% / 89% / 39% / 87% | not run | 10 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| SGD | RFE | grouped_components | 42 | 76% / 81% / 93% / 76% | not run | 25 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| SGD | RFE | historical_comparison | 42 | 76% / 81% / 93% / 76% | not run | 25 sec | not run | missing |  | historical split/implementation; not certified under all new fold rules; surrogate is not true LogitBoost |
| SGD | RFE | A_literal_reduce_first | 42 | 76% / 81% / 93% / 76% | 77.6750% / 42.0657% / 26.9852% / 95.3529% | 25 sec | 25.897426783000355 | ok | paper_protocol:diabetes:A_literal_reduce_first:seed42:ROS:RFE:SGD:v2 | paper protocol - not a valid generalisation estimate |
| SGD | RFE | C_fully_group_safe | 42 | 76% / 81% / 93% / 76% | not run | 25 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| SGD | RFE | A_literal_reduce_first | 0 | 76% / 81% / 93% / 76% | not run | 25 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| SGD | RFE | C_fully_group_safe | 0 | 76% / 81% / 93% / 76% | not run | 25 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| SGD | RFE | A_literal_reduce_first | 1 | 76% / 81% / 93% / 76% | not run | 25 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| SGD | RFE | C_fully_group_safe | 1 | 76% / 81% / 93% / 76% | not run | 25 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| SGD | RFE | A_literal_reduce_first | 2 | 76% / 81% / 93% / 76% | not run | 25 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| SGD | RFE | C_fully_group_safe | 2 | 76% / 81% / 93% / 76% | not run | 25 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| XGBoost | RFE | grouped_components | 42 | 92% / 93% / 52% / 88% | not run | 28 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| XGBoost | RFE | historical_comparison | 42 | 92% / 93% / 52% / 88% | not run | 28 sec | not run | missing |  | historical split/implementation; not certified under all new fold rules; surrogate is not true LogitBoost |
| XGBoost | RFE | A_literal_reduce_first | 42 | 92% / 93% / 52% / 88% | 89.0200% / 59.0757% / 43.2351% / 93.2353% | 28 sec | 24.0688489070003 | ok | paper_protocol:diabetes:A_literal_reduce_first:seed42:ROS:RFE:XGBoost:v2 | paper protocol - not a valid generalisation estimate |
| XGBoost | RFE | C_fully_group_safe | 42 | 92% / 93% / 52% / 88% | not run | 28 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| XGBoost | RFE | A_literal_reduce_first | 0 | 92% / 93% / 52% / 88% | not run | 28 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| XGBoost | RFE | C_fully_group_safe | 0 | 92% / 93% / 52% / 88% | not run | 28 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| XGBoost | RFE | A_literal_reduce_first | 1 | 92% / 93% / 52% / 88% | not run | 28 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| XGBoost | RFE | C_fully_group_safe | 1 | 92% / 93% / 52% / 88% | not run | 28 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| XGBoost | RFE | A_literal_reduce_first | 2 | 92% / 93% / 52% / 88% | not run | 28 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| XGBoost | RFE | C_fully_group_safe | 2 | 92% / 93% / 52% / 88% | not run | 28 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| LogitBoost | RFE | grouped_components | 42 | 91% / 92% / 50% / 90% | not run | 21 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| LogitBoost | RFE | historical_comparison | 42 | 91% / 92% / 50% / 90% | not run | 21 sec | not run | missing |  | historical split/implementation; not certified under all new fold rules; surrogate is not true LogitBoost |
| LogitBoost | RFE | A_literal_reduce_first | 42 | 91% / 92% / 50% / 90% | 91.8250% / 64.1840% / 51.1344% / 86.1765% | 21 sec | 75.8483304690003 | ok | paper_protocol:diabetes:A_literal_reduce_first:seed42:ROS:RFE:LogitBoost_surrogate:v2 | paper protocol - not a valid generalisation estimate |
| LogitBoost | RFE | C_fully_group_safe | 42 | 91% / 92% / 50% / 90% | not run | 21 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| LogitBoost | RFE | A_literal_reduce_first | 0 | 91% / 92% / 50% / 90% | not run | 21 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| LogitBoost | RFE | C_fully_group_safe | 0 | 91% / 92% / 50% / 90% | not run | 21 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| LogitBoost | RFE | A_literal_reduce_first | 1 | 91% / 92% / 50% / 90% | not run | 21 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| LogitBoost | RFE | C_fully_group_safe | 1 | 91% / 92% / 50% / 90% | not run | 21 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| LogitBoost | RFE | A_literal_reduce_first | 2 | 91% / 92% / 50% / 90% | not run | 21 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| LogitBoost | RFE | C_fully_group_safe | 2 | 91% / 92% / 50% / 90% | not run | 21 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| PaRSEL | RFE | grouped_components | 42 | 97% / 80% / 99% / 67% | not run | 1 min 3 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ; our primary comparison uses labelled surrogate meta-learner |
| PaRSEL | RFE | grouped_true_meta | 42 | 97% / 80% / 99% / 67% | not run | 1 min 3 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ; our primary comparison uses true LogitBoost meta-learner |
| PaRSEL | RFE | historical_comparison | 42 | 97% / 80% / 99% / 67% | 95.4402% / 72.3133% / 74.7177% / 70.0588% | 1 min 3 sec | 267.6361331570006 | ok | phase1:paper_faithful:ROS:RFE:PaRSEL:42 | historical split/implementation; not certified under all new fold rules; surrogate is not true LogitBoost |
| PaRSEL | RFE | A_literal_reduce_first | 42 | 97% / 80% / 99% / 67% | 96.9300% / 79.4511% / 92.1584% / 69.8235% | 1 min 3 sec | 172.25950637999995 | ok | paper_protocol:diabetes:A_literal_reduce_first:seed42:ROS:RFE:PaRSEL:v2 | paper protocol - not a valid generalisation estimate |
| PaRSEL | RFE | C_fully_group_safe | 42 | 97% / 80% / 99% / 67% | not run | 1 min 3 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| PaRSEL | RFE | A_literal_reduce_first | 0 | 97% / 80% / 99% / 67% | not run | 1 min 3 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| PaRSEL | RFE | C_fully_group_safe | 0 | 97% / 80% / 99% / 67% | not run | 1 min 3 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| PaRSEL | RFE | A_literal_reduce_first | 1 | 97% / 80% / 99% / 67% | not run | 1 min 3 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| PaRSEL | RFE | C_fully_group_safe | 1 | 97% / 80% / 99% / 67% | not run | 1 min 3 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| PaRSEL | RFE | A_literal_reduce_first | 2 | 97% / 80% / 99% / 67% | not run | 1 min 3 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| PaRSEL | RFE | C_fully_group_safe | 2 | 97% / 80% / 99% / 67% | not run | 1 min 3 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| PAC | LDA | grouped_components | 42 | 79% / 84% / 28% / 79% | not run | 12 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| PAC | LDA | historical_comparison | 42 | 79% / 84% / 28% / 79% | 88.8756% / 56.1057% / 42.2084% / 83.6471% | 12 sec | 0.3706629600001179 | ok | phase1:paper_faithful:ROS:LDA:PAC:42 | historical split/implementation; not certified under all new fold rules; surrogate is not true LogitBoost |
| PAC | LDA | A_literal_reduce_first | 42 | 79% / 84% / 28% / 79% | 88.6600% / 56.1993% / 41.8344% / 85.5882% | 12 sec | 0.5711452220002684 | ok | paper_protocol:diabetes:A_literal_reduce_first:seed42:ROS:LDA:PAC:v2 | paper protocol - not a valid generalisation estimate |
| PAC | LDA | C_fully_group_safe | 42 | 79% / 84% / 28% / 79% | not run | 12 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| PAC | LDA | A_literal_reduce_first | 0 | 79% / 84% / 28% / 79% | not run | 12 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| PAC | LDA | C_fully_group_safe | 0 | 79% / 84% / 28% / 79% | not run | 12 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| PAC | LDA | A_literal_reduce_first | 1 | 79% / 84% / 28% / 79% | not run | 12 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| PAC | LDA | C_fully_group_safe | 1 | 79% / 84% / 28% / 79% | not run | 12 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| PAC | LDA | A_literal_reduce_first | 2 | 79% / 84% / 28% / 79% | not run | 12 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| PAC | LDA | C_fully_group_safe | 2 | 79% / 84% / 28% / 79% | not run | 12 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| Ridge | LDA | grouped_components | 42 | 87% / 89% / 38% / 81% | not run | 26 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| Ridge | LDA | historical_comparison | 42 | 87% / 89% / 38% / 81% | 89.8955% / 57.8695% / 44.8176% / 81.6471% | 26 sec | 0.7029020310001215 | ok | phase1:paper_faithful:ROS:LDA:Ridge:42 | historical split/implementation; not certified under all new fold rules; surrogate is not true LogitBoost |
| Ridge | LDA | A_literal_reduce_first | 42 | 87% / 89% / 38% / 81% | 89.8650% / 58.3693% / 44.8406% / 83.5882% | 26 sec | 0.6577192210002067 | ok | paper_protocol:diabetes:A_literal_reduce_first:seed42:ROS:LDA:Ridge:v2 | paper protocol - not a valid generalisation estimate |
| Ridge | LDA | C_fully_group_safe | 42 | 87% / 89% / 38% / 81% | not run | 26 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| Ridge | LDA | A_literal_reduce_first | 0 | 87% / 89% / 38% / 81% | not run | 26 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| Ridge | LDA | C_fully_group_safe | 0 | 87% / 89% / 38% / 81% | not run | 26 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| Ridge | LDA | A_literal_reduce_first | 1 | 87% / 89% / 38% / 81% | not run | 26 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| Ridge | LDA | C_fully_group_safe | 1 | 87% / 89% / 38% / 81% | not run | 26 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| Ridge | LDA | A_literal_reduce_first | 2 | 87% / 89% / 38% / 81% | not run | 26 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| Ridge | LDA | C_fully_group_safe | 2 | 87% / 89% / 38% / 81% | not run | 26 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| SGD | LDA | grouped_components | 42 | 87% / 89% / 93% / 87% | not run | 23 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| SGD | LDA | historical_comparison | 42 | 87% / 89% / 93% / 87% | 77.1761% / 41.3465% / 26.4508% / 94.6471% | 23 sec | 0.3610627130001376 | ok | phase1:paper_faithful:ROS:LDA:SGD:42 | historical split/implementation; not certified under all new fold rules; surrogate is not true LogitBoost |
| SGD | LDA | A_literal_reduce_first | 42 | 87% / 89% / 93% / 87% | 64.3450% / 31.9886% / 19.0894% / 98.6471% | 23 sec | 0.5541885990000992 | ok | paper_protocol:diabetes:A_literal_reduce_first:seed42:ROS:LDA:SGD:v2 | paper protocol - not a valid generalisation estimate |
| SGD | LDA | C_fully_group_safe | 42 | 87% / 89% / 93% / 87% | not run | 23 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| SGD | LDA | A_literal_reduce_first | 0 | 87% / 89% / 93% / 87% | not run | 23 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| SGD | LDA | C_fully_group_safe | 0 | 87% / 89% / 93% / 87% | not run | 23 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| SGD | LDA | A_literal_reduce_first | 1 | 87% / 89% / 93% / 87% | not run | 23 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| SGD | LDA | C_fully_group_safe | 1 | 87% / 89% / 93% / 87% | not run | 23 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| SGD | LDA | A_literal_reduce_first | 2 | 87% / 89% / 93% / 87% | not run | 23 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| SGD | LDA | C_fully_group_safe | 2 | 87% / 89% / 93% / 87% | not run | 23 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| XGBoost | LDA | grouped_components | 42 | 87% / 90% / 39% / 80% | not run | 6 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| XGBoost | LDA | historical_comparison | 42 | 87% / 90% / 39% / 80% | 87.7156% / 54.1176% / 39.6443% / 85.2353% | 6 sec | 0.846595053999863 | ok | phase1:paper_faithful:ROS:LDA:XGBoost:42 | historical split/implementation; not certified under all new fold rules; surrogate is not true LogitBoost |
| XGBoost | LDA | A_literal_reduce_first | 42 | 87% / 90% / 39% / 80% | 86.5400% / 52.6056% / 37.5377% / 87.8824% | 6 sec | 0.8784675420001804 | ok | paper_protocol:diabetes:A_literal_reduce_first:seed42:ROS:LDA:XGBoost:v2 | paper protocol - not a valid generalisation estimate |
| XGBoost | LDA | C_fully_group_safe | 42 | 87% / 90% / 39% / 80% | not run | 6 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| XGBoost | LDA | A_literal_reduce_first | 0 | 87% / 90% / 39% / 80% | not run | 6 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| XGBoost | LDA | C_fully_group_safe | 0 | 87% / 90% / 39% / 80% | not run | 6 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| XGBoost | LDA | A_literal_reduce_first | 1 | 87% / 90% / 39% / 80% | not run | 6 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| XGBoost | LDA | C_fully_group_safe | 1 | 87% / 90% / 39% / 80% | not run | 6 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| XGBoost | LDA | A_literal_reduce_first | 2 | 87% / 90% / 39% / 80% | not run | 6 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| XGBoost | LDA | C_fully_group_safe | 2 | 87% / 90% / 39% / 80% | not run | 6 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| LogitBoost | LDA | grouped_components | 42 | 88% / 89% / 40% / 81% | not run | 18 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| LogitBoost | LDA | historical_comparison | 42 | 88% / 89% / 40% / 81% | 89.0005% / 55.7522% / 42.3594% / 81.5294% | 18 sec | 82.64638992800019 | ok | phase1:paper_faithful:ROS:LDA:LogitBoost_surrogate:42 | historical split/implementation; not certified under all new fold rules; surrogate is not true LogitBoost |
| LogitBoost | LDA | A_literal_reduce_first | 42 | 88% / 89% / 40% / 81% | 89.0500% / 56.2874% / 42.5982% / 82.9412% | 18 sec | 44.47967767699993 | ok | paper_protocol:diabetes:A_literal_reduce_first:seed42:ROS:LDA:LogitBoost_surrogate:v2 | paper protocol - not a valid generalisation estimate |
| LogitBoost | LDA | C_fully_group_safe | 42 | 88% / 89% / 40% / 81% | not run | 18 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| LogitBoost | LDA | A_literal_reduce_first | 0 | 88% / 89% / 40% / 81% | not run | 18 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| LogitBoost | LDA | C_fully_group_safe | 0 | 88% / 89% / 40% / 81% | not run | 18 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| LogitBoost | LDA | A_literal_reduce_first | 1 | 88% / 89% / 40% / 81% | not run | 18 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| LogitBoost | LDA | C_fully_group_safe | 1 | 88% / 89% / 40% / 81% | not run | 18 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| LogitBoost | LDA | A_literal_reduce_first | 2 | 88% / 89% / 40% / 81% | not run | 18 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| LogitBoost | LDA | C_fully_group_safe | 2 | 88% / 89% / 40% / 81% | not run | 18 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| PaRSEL | LDA | grouped_components | 42 | 97% / 81% / 99% / 64% | not run | 1 min 4 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ; our primary comparison uses labelled surrogate meta-learner |
| PaRSEL | LDA | grouped_true_meta | 42 | 97% / 81% / 99% / 64% | not run | 1 min 4 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ; our primary comparison uses true LogitBoost meta-learner |
| PaRSEL | LDA | historical_comparison | 42 | 97% / 81% / 99% / 64% | 90.1605% / 49.1736% / 43.8306% / 56.0000% | 1 min 4 sec | 71.27346616799878 | ok | phase1:paper_faithful:ROS:LDA:PaRSEL:42 | historical split/implementation; not certified under all new fold rules; surrogate is not true LogitBoost |
| PaRSEL | LDA | A_literal_reduce_first | 42 | 97% / 81% / 99% / 64% | 68.7900% / 26.9771% / 16.8370% / 67.8235% | 1 min 4 sec | 78.31479491900018 | ok | paper_protocol:diabetes:A_literal_reduce_first:seed42:ROS:LDA:PaRSEL:v2 | paper protocol - not a valid generalisation estimate |
| PaRSEL | LDA | C_fully_group_safe | 42 | 97% / 81% / 99% / 64% | not run | 1 min 4 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| PaRSEL | LDA | A_literal_reduce_first | 0 | 97% / 81% / 99% / 64% | not run | 1 min 4 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| PaRSEL | LDA | C_fully_group_safe | 0 | 97% / 81% / 99% / 64% | not run | 1 min 4 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| PaRSEL | LDA | A_literal_reduce_first | 1 | 97% / 81% / 99% / 64% | not run | 1 min 4 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| PaRSEL | LDA | C_fully_group_safe | 1 | 97% / 81% / 99% / 64% | not run | 1 min 4 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| PaRSEL | LDA | A_literal_reduce_first | 2 | 97% / 81% / 99% / 64% | not run | 1 min 4 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| PaRSEL | LDA | C_fully_group_safe | 2 | 97% / 81% / 99% / 64% | not run | 1 min 4 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| PAC | FA | grouped_components | 42 | 49% / 31% / 0% / 50% | not run | 8 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| PAC | FA | historical_comparison | 42 | 49% / 31% / 0% / 50% | 87.9606% / 54.8726% / 40.2640% / 86.1176% | 8 sec | 0.3466635880004105 | ok | phase1:paper_faithful:ROS:FA:PAC:42 | historical split/implementation; not certified under all new fold rules; surrogate is not true LogitBoost |
| PAC | FA | A_literal_reduce_first | 42 | 49% / 31% / 0% / 50% | not run | 8 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| PAC | FA | C_fully_group_safe | 42 | 49% / 31% / 0% / 50% | not run | 8 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| PAC | FA | A_literal_reduce_first | 0 | 49% / 31% / 0% / 50% | not run | 8 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| PAC | FA | C_fully_group_safe | 0 | 49% / 31% / 0% / 50% | not run | 8 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| PAC | FA | A_literal_reduce_first | 1 | 49% / 31% / 0% / 50% | not run | 8 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| PAC | FA | C_fully_group_safe | 1 | 49% / 31% / 0% / 50% | not run | 8 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| PAC | FA | A_literal_reduce_first | 2 | 49% / 31% / 0% / 50% | not run | 8 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| PAC | FA | C_fully_group_safe | 2 | 49% / 31% / 0% / 50% | not run | 8 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| Ridge | FA | grouped_components | 42 | 49% / 31% / 0% / 0% | not run | 9 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| Ridge | FA | historical_comparison | 42 | 49% / 31% / 0% / 0% | 88.8656% / 56.5294% / 42.3021% / 85.1765% | 9 sec | 0.47417644999950426 | ok | phase1:paper_faithful:ROS:FA:Ridge:42 | historical split/implementation; not certified under all new fold rules; surrogate is not true LogitBoost |
| Ridge | FA | A_literal_reduce_first | 42 | 49% / 31% / 0% / 0% | not run | 9 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| Ridge | FA | C_fully_group_safe | 42 | 49% / 31% / 0% / 0% | not run | 9 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| Ridge | FA | A_literal_reduce_first | 0 | 49% / 31% / 0% / 0% | not run | 9 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| Ridge | FA | C_fully_group_safe | 0 | 49% / 31% / 0% / 0% | not run | 9 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| Ridge | FA | A_literal_reduce_first | 1 | 49% / 31% / 0% / 0% | not run | 9 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| Ridge | FA | C_fully_group_safe | 1 | 49% / 31% / 0% / 0% | not run | 9 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| Ridge | FA | A_literal_reduce_first | 2 | 49% / 31% / 0% / 0% | not run | 9 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| Ridge | FA | C_fully_group_safe | 2 | 49% / 31% / 0% / 0% | not run | 9 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| SGD | FA | grouped_components | 42 | 50% / 33% / 25% / 50% | not run | 14 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| SGD | FA | historical_comparison | 42 | 50% / 33% / 25% / 50% | 76.2412% / 40.4660% / 25.7084% / 95.0000% | 14 sec | 0.18854519500018796 | ok | phase1:paper_faithful:ROS:FA:SGD:42 | historical split/implementation; not certified under all new fold rules; surrogate is not true LogitBoost |
| SGD | FA | A_literal_reduce_first | 42 | 50% / 33% / 25% / 50% | not run | 14 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| SGD | FA | C_fully_group_safe | 42 | 50% / 33% / 25% / 50% | not run | 14 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| SGD | FA | A_literal_reduce_first | 0 | 50% / 33% / 25% / 50% | not run | 14 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| SGD | FA | C_fully_group_safe | 0 | 50% / 33% / 25% / 50% | not run | 14 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| SGD | FA | A_literal_reduce_first | 1 | 50% / 33% / 25% / 50% | not run | 14 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| SGD | FA | C_fully_group_safe | 1 | 50% / 33% / 25% / 50% | not run | 14 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| SGD | FA | A_literal_reduce_first | 2 | 50% / 33% / 25% / 50% | not run | 14 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| SGD | FA | C_fully_group_safe | 2 | 50% / 33% / 25% / 50% | not run | 14 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| XGBoost | FA | grouped_components | 42 | 49% / 33% / 0% / 0% | not run | 14 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| XGBoost | FA | historical_comparison | 42 | 49% / 33% / 0% / 0% | 88.0356% / 55.3295% / 40.5250% / 87.1765% | 14 sec | 0.622866802000317 | ok | phase1:paper_faithful:ROS:FA:XGBoost:42 | historical split/implementation; not certified under all new fold rules; surrogate is not true LogitBoost |
| XGBoost | FA | A_literal_reduce_first | 42 | 49% / 33% / 0% / 0% | not run | 14 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| XGBoost | FA | C_fully_group_safe | 42 | 49% / 33% / 0% / 0% | not run | 14 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| XGBoost | FA | A_literal_reduce_first | 0 | 49% / 33% / 0% / 0% | not run | 14 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| XGBoost | FA | C_fully_group_safe | 0 | 49% / 33% / 0% / 0% | not run | 14 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| XGBoost | FA | A_literal_reduce_first | 1 | 49% / 33% / 0% / 0% | not run | 14 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| XGBoost | FA | C_fully_group_safe | 1 | 49% / 33% / 0% / 0% | not run | 14 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| XGBoost | FA | A_literal_reduce_first | 2 | 49% / 33% / 0% / 0% | not run | 14 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| XGBoost | FA | C_fully_group_safe | 2 | 49% / 33% / 0% / 0% | not run | 14 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| LogitBoost | FA | grouped_components | 42 | 49% / 33% / 0% / 0% | not run | 9 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ |
| LogitBoost | FA | historical_comparison | 42 | 49% / 33% / 0% / 0% | 90.0905% / 58.1857% / 45.3618% / 81.1176% | 9 sec | 142.7004004419996 | ok | phase1:paper_faithful:ROS:FA:LogitBoost_surrogate:42 | historical split/implementation; not certified under all new fold rules; surrogate is not true LogitBoost |
| LogitBoost | FA | A_literal_reduce_first | 42 | 49% / 33% / 0% / 0% | not run | 9 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| LogitBoost | FA | C_fully_group_safe | 42 | 49% / 33% / 0% / 0% | not run | 9 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| LogitBoost | FA | A_literal_reduce_first | 0 | 49% / 33% / 0% / 0% | not run | 9 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| LogitBoost | FA | C_fully_group_safe | 0 | 49% / 33% / 0% / 0% | not run | 9 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| LogitBoost | FA | A_literal_reduce_first | 1 | 49% / 33% / 0% / 0% | not run | 9 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| LogitBoost | FA | C_fully_group_safe | 1 | 49% / 33% / 0% / 0% | not run | 9 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| LogitBoost | FA | A_literal_reduce_first | 2 | 49% / 33% / 0% / 0% | not run | 9 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| LogitBoost | FA | C_fully_group_safe | 2 | 49% / 33% / 0% / 0% | not run | 9 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| PaRSEL | FA | grouped_components | 42 | 50% / 0% / 0% / 0% | not run | 13 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ; our primary comparison uses labelled surrogate meta-learner |
| PaRSEL | FA | grouped_true_meta | 42 | 50% / 0% / 0% / 0% | not run | 13 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ; our primary comparison uses true LogitBoost meta-learner |
| PaRSEL | FA | historical_comparison | 42 | 50% / 0% / 0% / 0% | failed | 13 sec | not run | failed | phase1:paper_faithful:ROS:FA:PaRSEL:42 | historical split/implementation; not certified under all new fold rules; surrogate is not true LogitBoost; Interrupted after >10 minutes: FA stack did not checkpoint; execution exceeded watchdog policy |
| PaRSEL | FA | A_literal_reduce_first | 42 | 50% / 0% / 0% / 0% | not run | 13 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| PaRSEL | FA | C_fully_group_safe | 42 | 50% / 0% / 0% / 0% | not run | 13 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| PaRSEL | FA | A_literal_reduce_first | 0 | 50% / 0% / 0% / 0% | not run | 13 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| PaRSEL | FA | C_fully_group_safe | 0 | 50% / 0% / 0% / 0% | not run | 13 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| PaRSEL | FA | A_literal_reduce_first | 1 | 50% / 0% / 0% / 0% | not run | 13 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| PaRSEL | FA | C_fully_group_safe | 1 | 50% / 0% / 0% / 0% | not run | 13 sec | not run | missing |  | corrected grouped C; requires valid provenance |
| PaRSEL | FA | A_literal_reduce_first | 2 | 50% / 0% / 0% / 0% | not run | 13 sec | not run | missing |  | paper protocol - not a valid generalisation estimate |
| PaRSEL | FA | C_fully_group_safe | 2 | 50% / 0% / 0% / 0% | not run | 13 sec | not run | missing |  | corrected grouped C; requires valid provenance |
