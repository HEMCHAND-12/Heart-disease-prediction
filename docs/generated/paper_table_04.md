# Paper Table 4: evidence comparison

Values: accuracy / F1 / precision / recall. Our F1 is binary; the paper's averaging conventions are not fully specified. Paper times are raw printed strings; our fit timers and hardware differ.

| Model | Reducer | Variant | Seed | Paper (%) | Ours (%) | Paper time | Our seconds | Status | Run key | Note |
|---|---|---|---:|---|---|---|---|---|---|---|
| PAC | LDA | training_CV_selected | 42 | 91% / 90% / 91% / 90% | not run | 15 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ; re-implementation, not reference code; only selected candidate is test-scored |
| Ridge | LDA | training_CV_selected | 42 | 91% / 90% / 87% / 95% | not run | 12 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ; re-implementation, not reference code; only selected candidate is test-scored |
| SGD | LDA | training_CV_selected | 42 | 91% / 91% / 91% / 91% | not run | 10 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ; re-implementation, not reference code; only selected candidate is test-scored |
| XGBoost | LDA | training_CV_selected | 42 | 91% / 90% / 92% / 59% | not run | 15 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ; re-implementation, not reference code; only selected candidate is test-scored |
| LogitBoost | LDA | training_CV_selected | 42 | 91% / 91% / 90% / 92% | not run | 14 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ; re-implementation, not reference code; only selected candidate is test-scored |
| PaRSEL | LDA | training_CV_selected | 42 | 98% / 95% / 94% / 97% | not run | 10 sec | not run | missing |  | similar configuration, not exact replication; split/parameters may differ; re-implementation, not reference code; our primary comparison uses labelled surrogate meta-learner; only selected candidate is test-scored |
