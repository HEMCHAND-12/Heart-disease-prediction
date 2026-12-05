# Component implementation notes — 2026-12-03

This change implements and tests components; it does not evaluate them on project test sets. Unit-test losses and synthetic fit checks are not research results. Historical run keys, model names and saved pipelines retain their original meaning.

## Samplers

The machine-readable [release audit](sampler_release_audit.json) inspects one published wheel/source archive per release for all 52 smote-variants releases returned by PyPI, verifies each archive hash, and searches class declarations. No inspected archive declares `ProWRAS` or `LoRAS`. This is static source evidence, not a claim that every old dependency combination installs or imports. Installed 1.0.1 exposes `MWMOTE` and `RWO_sampling`. ProWSyn is a different method and is never used as ProWRAS.

`ProWRAS_reimplementation` and `LoRAS_reimplementation` are **re-implementation, not reference code**. The classes and factory keys say so explicitly. Existing `make_sampler('ProWRAS')` and historical result rows are not silently redirected.

Primary algorithm sources:

- Bej et al., [ProWRAS, Algorithms 1–3](https://arxiv.org/html/2107.07349), and the authors' [reference repository](https://github.com/COSPOV/ProWRAS).
- Bej et al., [LoRAS paper](https://doi.org/10.1007/s10994-020-05913-4) and the authors' [reference repository](https://github.com/sbi-rostock/LoRAS).
- Noor et al., local supplied PDF, Algorithms 1, 2, 6 and 8. Its short outlines do not specify enough implementation detail on their own.

ProWRAS partitions minority rows into successive proximity layers: each layer is the union of minority neighbors queried from majority points; remaining minority rows form the final layer. Layer weights decrease exponentially with depth. The weight controls the convex-combination count. The low-dimensional branch interpolates original local points; the higher-dimensional branch combines noisy shadows. LoRAS combines Gaussian shadows from local minority neighborhoods.

Explicit project choices: default neighborhood size 5; 10 shadows per parent; Gaussian standard deviation 0.005 times each training-minority feature standard deviation. LoRAS defaults its combination size to input dimension. ProWRAS uses five layers, theta 1 and maximum combination size 10. Sampling of shadow indices allows replacement; convex weights follow a uniform Dirichlet distribution. ProWRAS uses largest-remainder allocation instead of independent ceiling allocation to generate exactly the class deficit. Constant dimensions receive zero noise. These choices are not claimed to be Noor's undocumented settings or bitwise equivalent to author code. Author-code numerical equivalence has not been established.

Both implementations accept finite numeric binary training arrays, support arbitrary binary labels, copy inputs, preserve original rows as the output prefix, and return a balanced copy unchanged when counts are equal. They have no test-data or transform argument. Use them inside an imblearn training pipeline or a fold-local training path. No sampler can detect that a caller has wrongly concatenated test rows into its training argument; the tested pipeline and grouped runner enforce that boundary. Encoded categorical columns are treated numerically, as with the existing synthetic samplers; these are not categorical-aware variants.

`MWMOTE_reference` and `RWOS_reference` adapt smote-variants 1.0.1's `.sample()` interface to `.fit_resample()`. They remain **package implementations**, not project reimplementations. Their source cites Barua et al. (MWMOTE) and Zhang/Li (RWO-Sampling), matching Noor's references 26 and 28. RWO's source uses minority per-feature standard deviations scaled by the square root of minority count and Gaussian perturbations. No method is substituted merely because its name is similar. Synthetic tests cover counts, determinism and input isolation for all four requested methods.

The heart experiment policy remains a documented no-op when the class-count gap is within 1%. Component result rows record before/after counts; a no-op is not evidence of a balancing benefit.

## True binary LogitBoost

`LogitBoost_true` constructs `LogitBoostClassifier` in `scripts/logitboost.py`. It implements weighted least-squares Newton updates for additive logistic regression: start F=0, compute p=sigmoid(2F), curvature p(1-p), and working response (y-p)/curvature; fit a weighted regression tree and update F by half the shrunken prediction. The decision function returns full log-odds 2F. Sample weights multiply curvature weights. Curvature flooring and working-response clipping keep arithmetic finite.

Source: Friedman, Hastie and Tibshirani, [Additive logistic regression: a statistical view of boosting](https://doi.org/10.1214/aos/1016218223); the [LogitBoost implementation documentation](https://logitboost.readthedocs.io/logitboost.html) also documents regression stumps and response clipping. The default is 50 regression stumps, learning rate 1, response clipping at 4, and a 1e-12 curvature floor. There is no trimming, bootstrap, validation-based stopping or test-dependent selection. Only binary targets are supported. These are project defaults, not tuned or claimed to reproduce Noor's omitted settings.

`LogitBoost_surrogate` still constructs the original `GradientBoostingClassifier` with its original paper-parameter settings. The actual Newton algorithm and the surrogate have different explicit factory keys and run identities. Tests independently construct the expected first weighted-regression step, check label/probability behavior, determinism, fitting with weights, invalid inputs, and the distinct surrogate class.

## E3 learner definitions

`LightGBM` and `CatBoost` are optional lazy-loaded numeric base-learner definitions exposed through `make_model`. Their pinned versions are `lightgbm==4.7.0` and `catboost==1.2.10` in requirements.txt; both installed and passed small synthetic fit tests on Python 3.14. No project E3 results were produced.

LightGBM uses 100 estimators, learning rate 0.05, 15 leaves, deterministic column-wise CPU training, seed 42 and one thread. CatBoost uses 100 iterations, depth 5, learning rate 0.05, CPU, seed 42 and one thread, with logging/file output disabled. Overrides are explicit factory arguments. No hyperparameter search is performed by these definitions.

## Future evaluation commands

`scripts/component_experiments.py` is plan-only by default. `--execute` enables a separate append-only component ledger and durable per-key attempt markers. It uses grouped outer/OOF splits and fold-local preprocessing/reduction/sampling through corrected C. Fixed estimator decisions are used; no test threshold search is added. The surrogate ProWRAS/LDA comparator has the same identity across suites, preventing duplicate scoring. Before/after class counts, timeout, source hash and code hash are recorded. Interrupted keys remain blocked; explicit version changes recover unscored attempts. No component experiment was executed in this code-only pass. Search/tuning, external validation and publication packaging remain separate unfinished master-task work.

### Once-only guard follow-up

Successful component identities now remain blocked from repeat scoring even when the code digest changes. A recovery version is limited to unscored attempts. Regression tests exercise both a version change and a code-hash change. Future component rows also explicitly record `split_protocol` and the measured predictor-overlap count before fitting. No component ledger existed at this schema change, and no historical row was rewritten.
