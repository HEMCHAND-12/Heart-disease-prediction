# Three-Minute Demo Script

## 0:00–0:20 — Introduce the app

- Start from the repository root with `streamlit run app.py`.
- Point out the notice: “For educational use only, not a medical diagnosis. Trained on a public dataset.”
- Explain that each selector loads its own saved pipeline and frozen thresholds.

## 0:20–1:20 — Diabetes risk

- Select **Diabetes risk**.
- Check that gender and smoking history use the dataset's original labels, hypertension and heart disease show **No/Yes**, and the gender help notes that “Other” is rare in training.
- Enter a demonstration profile using the training-range controls for age (years), BMI, HbA1c, and blood glucose.
- Leave **Default: validation max-F1** selected. Press **Estimate** and identify the probability, frozen threshold, and predicted class.
- Switch to **Screening: validation recall ≥ 0.90** and estimate again. Explain that the score is not claimed to be calibrated and that the operating point is not a diagnosis; on test it reached 87.06% recall and 91.93% specificity.

## 1:20–2:35 — Heart disease risk

- Select **Heart disease risk**.
- Confirm that gender, cholesterol, glucose, smoking, alcohol, and physical activity use readable choices. Point out the note that Woman/Man coding is inferred from the dataset and is not documented by its source.
- Enter age in years, height in cm, weight in kg, and systolic/diastolic pressure in mmHg, then choose cholesterol and glucose categories and No/Yes for smoking, alcohol, and physical activity.
- Keep the default max-F1 threshold; press **Estimate** and identify the probability, threshold, and predicted class.
- Temporarily enter a height below 100 cm or diastolic pressure at/above systolic. Show the validation warning and that no estimate is produced; restore plausible values before continuing. The audit bounds are height 100–250 cm, weight 20–300 kg, systolic 60–250 mmHg, and diastolic 30–150 mmHg.
- Switch to the screening option. Explain that its test recall was 89.98%, with specificity of 40.55%, so many negative cases are flagged. The displayed score is uncalibrated.

## 2:35–3:00 — Close with scope

- Reiterate that labels are mapped to the saved dataset codes and the fitted pipeline applies the training preprocessing; invalid heart measurements are warned about rather than silently changed.
- The diabetes screen uses the final SMOTE + PaRSEL stack; the heart screen uses the standalone surrogate + RFE pipeline.
- Close by pointing to `docs/final_report.md` for the paper comparison and limitations, and `docs/heart_data_audit.md` for the cardiovascular source audit.
