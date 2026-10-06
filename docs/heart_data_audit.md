# Cardiovascular data audit

## Source identity

- Repository source: `data/cardio_train.csv`, read with `sep=";"`.
- Last source-changing commit: `3e1631ce968eac591aa14b9018066d837c0fc062` (2026-09-30, “Add paper-matched balanced training dataset”).
- Tracked source: 70,000 rows; SHA-256 `21a705d23381b0dfd6a6416da701b490744f1fc3b47e9ff3db3968c420ffa10c`.
- Loose project-root copy `cardio_train.csv`: 70,000 rows; SHA-256 `21a705d23381b0dfd6a6416da701b490744f1fc3b47e9ff3db3968c420ffa10c`.
- The files are byte-identical. The loose copy is not used, modified, or added to Git; all processing starts from the repository source above.
- Tracked-source schema: 13 columns. Target: `cardio`.

## Schema and integrity

Columns, in source order: `id`, `age`, `gender`, `height`, `weight`, `ap_hi`, `ap_lo`, `cholesterol`, `gluc`, `smoke`, `alco`, `active`, `cardio`.

There are no null cells and no exact duplicate full rows. Class counts are 35,021 negative (`cardio=0`) and 34,979 positive (`cardio=1`), or 50.03% and 49.97%. The seed-42 stratified split has 28,017/27,983 training and 7,004/6,996 test examples by class. Because the class-count gap is below 1%, ROS, SMOTE, and ADASYN are explicitly skipped as no-ops in the experiment runner; no balancing benefit will be claimed. The sampler rows document this no-op, while model/reducer comparisons are the substantive comparisons.

The optional `smote_variants` import raises `ModuleNotFoundError` in the available environment. ProWRAS is therefore recorded as unavailable; no package installation or substitute was used.

The audited raw ranges are: age 10,798–23,713 days; height 55–250 cm; weight 10–200 kg; systolic pressure (`ap_hi`) −150–16,020; diastolic pressure (`ap_lo`) −70–11,000. For transparent plausibility screening, this audit flags height outside 100–250 cm, weight outside 20–300 kg, systolic pressure outside 60–250, diastolic pressure outside 30–150, and systolic pressure below diastolic pressure. Counts are: height below 100 cm 29 / above 250 cm 0; weight below 20 kg 2 / above 300 kg 0; systolic below 60 188 / above 250 40; diastolic below 30 53 / above 150 975; systolic below diastolic 1,234. The BP flags overlap; 1,325 distinct rows meet at least one BP rule, and 1,352 distinct rows meet at least one of all listed height, weight, and BP rules. These are data-quality screening flags, not diagnoses or claims that every flagged measurement is impossible. No flagged row is deleted; the train-fitted clipping policy handles numeric extremes consistently.

## Comparison with Noor et al. Table 12

Table 12 describes approximately 50,000 examples and 11 input features. This repository source contains 70,000 rows and 11 predictors after excluding the record identifier and target (13 source columns total). The source is 20,000 rows larger than the approximate Table 12 size. No rows are subsampled to match the paper because the paper's Table 12 procedure does not specify that operation. Table 12's reported ProWRAS + LDA values are compared descriptively with our result; the dataset-size and available-sampler differences are recorded as comparability limitations.

## Reproducible processing policy

The raw tracked source is read-only. `scripts/heart_track.py` creates a deterministic stratified 80/20 split (`random_state=42`) in `splits/heart_cardio_train.csv` and `splits/heart_cardio_test.csv` under variant `heart_cardio`. It omits the record identifier from model inputs and converts age from days to years in the derived split files. No source rows are removed: the implausibility flags remain available for auditing. Continuous-feature 1.5-IQR clipping bounds are learned only from the training split and applied unchanged to training, validation, and test rows. Encoders, scalers, reducers, samplers, model parameters, calibration (if any), and operating thresholds are fit or selected on training data only. The stratified test split is held out and never used for model selection or preprocessing fit.

The split files are generated artifacts and are not substitutes for, or edits to, the tracked source. The source hash, commit, split seed, and split sizes are repeated in the heart model card.
