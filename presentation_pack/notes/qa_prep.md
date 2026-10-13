# Viva Q&A preparation

1. **What is the project about?**
   It critically reproduces the main PaRSEL experiments on the matching diabetes dataset and adds leakage-aware analyses plus a separate cardiovascular extension.

2. **Why does a paper titled as a heart-disease study use diabetes data in its main tables?**
   The paper's primary reported features and class counts match the diabetes dataset, although the word “diabetes” never appears in the paper.

3. **Why do your numbers differ from Noor et al.'s?**
   The split and preprocessing are not fully specified in the paper, the project uses train-only fitting and group-safe handling, and its LogitBoost implementation is a documented surrogate.

4. **Why can accuracy mislead on the diabetes task?**
   The held-out diabetes set is strongly imbalanced, with 8.50% positive prevalence; accuracy can hide weak minority-class detection.

5. **How did you prevent test leakage?**
   Encoders, scalers, clipping bounds, reducers, samplers, models, calibration, and thresholds are fitted or selected using training-side data; final evaluation uses the untouched test split.

6. **How was stacking trained without leaking validation labels into meta-features?**
   The meta-layer uses out-of-fold base-model predictions, with sampling inside each training fold.

7. **Why did stacking not beat its meta-learner?**
   E4 found the logistic-regression meta-learner performed strongly on measured comparisons; adding the stack's structure did not guarantee gains, and results varied by metric.

8. **What does “partially reproduced: SGD at 2 components only” mean?**
   Among the reported Factor Analysis follow-up, only standalone SGD at two components showed the reported collapse; the other standalone models did not.

9. **Why did you use a LogitBoost-style surrogate?**
   The paper did not specify enough implementation detail for a canonical reproducible LogitBoost fit, so the project documents its gradient-boosting substitute.

10. **What do the two diabetes thresholds mean?**
    Max-F1 is the default threshold selected for validation F1; the screening threshold is the highest validation threshold meeting recall of at least 0.90.

11. **Was the diabetes 0.90 validation recall target met on test?**
    No. Test recall at the screening threshold was 87.06%.

12. **Why is the screening threshold not automatically better?**
    It increases recall while reducing precision and specificity, so it represents a trade-off rather than universal improvement.

13. **What did the paired tests establish?**
    They found detectable paired differences for some comparisons; the report uses them to qualify claims, not to establish clinical superiority.

14. **Why does the report say PaRSEL and its surrogate had no significant error difference in the RFE checks?**
    McNemar tests were not significant in those checks, while DeLong tests favored the surrogate's ROC-AUC; the two tests assess different outcomes.

15. **What is E6's calibration conclusion?**
    Isotonic calibration reduced the observed Brier score, but selected max-F1 predictions were unchanged and no candidate-matched CV comparison was available.

16. **What does E7 add?**
    It provides SHAP summary, waterfall, and age-dependence plots plus test-set subgroup metrics by gender and age band.

17. **Why is the “Other” gender subgroup not interpreted?**
    It has only three test examples and no positive cases, too few for a meaningful subgroup conclusion.

18. **Why is the heart experiment kept separate?**
    It uses a different tracked source, target, split variant, pipeline, model artifact, and result ledger; the datasets are not merged.

19. **Why do the heart classes make oversampling a no-op?**
    The tracked source has 35,021 negative and 34,979 positive labels, already close to 50/50, so the project claims no balancing benefit.

20. **Why is the heart score about 71% rather than the paper's 98% accuracy?**
    The project has 70,000 rather than approximately 50,000 source rows, ProWRAS is unavailable, and the split, preprocessing, and implementation details differ; these are plausible factors, not proven causes.

21. **Why could you not run the exact heart Table 12 configuration?**
    ProWRAS could not be imported, so the ProWRAS + LDA cell is unavailable and marked not comparable.

22. **Why is the final heart model a surrogate + RFE and not the top CV model?**
    XGBoost + RFE had the highest mean CV F1 but exceeded the 600-second full-training limit; the saved surrogate + RFE was the next highest-CV candidate whose required fits completed.

23. **What does the heart screening threshold mean?**
    It was selected on a training-side validation partition to reach recall of at least 0.90; test recall was 89.98% and specificity was 40.55%.

24. **What are the main limitations?**
    The paper's protocol is underspecified, the surrogate is not canonical LogitBoost, specialized samplers are unavailable, the heart setup is not configuration-matched, and results use one held-out split.

25. **What would you do next?**
    Complete the planned E3 base-layer/drop-one ablations and E8 external Pima validation, keeping external data out of model development and documenting label/population differences.


## Additional questions

26. **Why is the heart result not an exact replication of Table 12?**
   ProWRAS is unavailable, the source contains 70,000 rows rather than approximately 50,000, and preprocessing and split details differ.

27. **What does the heart screening operating point cost?**
   It reached 89.98% recall with 40.55% specificity on the held-out test set, so it produces many false positives. Source: `results/heart_model_test_predictions.csv`; `docs/final_report.md` Table 23.

28. **Why are the diabetes and heart data kept separate?**
   They have separate targets, source datasets, splits, pipelines, artifacts, and ledgers. Source: `README.md`; `docs/heart_data_audit.md`.

29. **What comparison is strongest for the diabetes headline?**
   The same held-out diabetes split compares the saved baseline and final model, but the paper protocol itself is incompletely specified; report this as a descriptive, non-matched comparison. Source: `docs/final_report.md` Tables 1–2, 15.

30. **Which paper inconsistencies matter most?**
   Base-model F1 does not always agree with precision and recall, PaRSEL rows are nearly identical across balancers, FA rows show constant predictions, and ROS+RFE PAC reports 49% accuracy alongside 90% F1. Source: `results/comparison_to_paper.md`; `docs/decisions.md`.
