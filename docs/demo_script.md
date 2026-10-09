# Three-Minute Demo Script

## 0:00–0:20 — Introduce the app

- Start from the repository root with `streamlit run app.py`.
- Point out the notice: “For educational use only, not a medical diagnosis. Trained on a public dataset.”
- Explain that each selector loads its own saved pipeline and frozen thresholds.

## 0:20–1:20 — Diabetes risk

- Select **Diabetes risk**.
- Enter a demonstration profile using the visible training-range controls for gender, age, hypertension, heart disease, smoking history, BMI, HbA1c, and blood glucose.
- Leave **Default: validation max-F1** selected. Press **Estimate** and identify the probability, frozen threshold, and predicted class.
- Switch to **Screening: validation recall ≥ 0.90** and estimate again. Explain that this is a different operating point, not a diagnosis; on test it reached 87.06% recall and 91.93% specificity.

## 1:20–2:35 — Heart disease risk

- Select **Heart disease risk**.
- Enter values using the displayed ranges for age, gender, height, weight, systolic and diastolic pressure, cholesterol, glucose, smoking, alcohol, and physical activity.
- Keep the default max-F1 threshold; press **Estimate** and identify the probability, threshold, and predicted class.
- Switch to the screening option. Explain that its test recall was 89.98%, with specificity of 40.55%, so many negative cases are flagged.

## 2:35–3:00 — Close with scope

- Reiterate that the app passes raw fields to the saved pipeline, which performs the same fitted preprocessing used in training.
- The diabetes screen uses the final SMOTE + PaRSEL stack; the heart screen uses the standalone surrogate + RFE pipeline.
- Close by pointing to `docs/final_report.md` for the paper comparison and limitations, and `docs/heart_data_audit.md` for the cardiovascular source audit.
