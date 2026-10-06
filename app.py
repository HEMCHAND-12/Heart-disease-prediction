"""Streamlit demo for the frozen PaRSEL educational model."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import pandas as pd

ROOT = Path(__file__).resolve().parent
MODEL_PATH = ROOT / "models" / "final_model.joblib"
CARD_PATH = ROOT / "models" / "final_model_card.json"
NOTICE = "For educational use only, not a medical diagnosis. Trained on a public dataset."
DEFAULT_THRESHOLD = "max_f1"


def score_input(
    pipeline: Any, values: dict[str, Any], threshold_name: str = DEFAULT_THRESHOLD
) -> dict[str, Any]:
    """Send raw values to the saved pipeline and apply its frozen threshold."""
    from scripts.run_experiments import FEATURES

    row = pd.DataFrame([{feature: values[feature] for feature in FEATURES}], columns=FEATURES)
    probability = float(pipeline.predict_proba(row)[0, 1])
    estimator = pipeline.named_steps["parsel"]
    if threshold_name not in estimator.thresholds_:
        raise ValueError(f"Unknown threshold option: {threshold_name}")
    threshold = float(estimator.thresholds_[threshold_name])
    return {
        "probability": probability,
        "threshold": threshold,
        "predicted_class": int(probability >= threshold),
        "threshold_name": threshold_name,
    }


def _main() -> None:
    import joblib
    import streamlit as st

    st.set_page_config(page_title="PaRSEL diabetes-risk demo", page_icon="🩺")
    st.title("PaRSEL diabetes-risk demo")
    st.warning(NOTICE, icon="⚠️")
    if not MODEL_PATH.is_file() or not CARD_PATH.is_file():
        st.error("The saved model is unavailable. Complete the final-model training step first.")
        return

    pipeline = joblib.load(MODEL_PATH)
    card = json.loads(CARD_PATH.read_text(encoding="utf-8"))
    model = pipeline.named_steps["parsel"]
    categories = card["categorical_inputs"]
    ranges = card["training_input_ranges"]

    st.subheader("Enter the eight model inputs")
    left, right = st.columns(2)
    with left:
        gender = st.selectbox("Gender", categories["gender"])
        age = st.number_input(
            "Age",
            min_value=float(ranges["age"][0]),
            max_value=float(ranges["age"][1]),
            value=float(min(max(45, ranges["age"][0]), ranges["age"][1])),
            step=1.0,
        )
        hypertension = st.selectbox(
            "Hypertension", [0, 1], format_func=lambda value: "Yes" if value else "No"
        )
        heart_disease = st.selectbox(
            "Heart disease", [0, 1], format_func=lambda value: "Yes" if value else "No"
        )
    with right:
        smoking_history = st.selectbox("Smoking history", categories["smoking_history"])
        bmi = st.number_input(
            "BMI",
            min_value=float(ranges["bmi"][0]),
            max_value=float(ranges["bmi"][1]),
            value=float(min(max(27, ranges["bmi"][0]), ranges["bmi"][1])),
            step=0.1,
        )
        hba1c = st.number_input(
            "HbA1c level",
            min_value=float(ranges["HbA1c_level"][0]),
            max_value=float(ranges["HbA1c_level"][1]),
            value=float(min(max(5.5, ranges["HbA1c_level"][0]), ranges["HbA1c_level"][1])),
            step=0.1,
        )
        glucose = st.number_input(
            "Blood glucose level",
            min_value=float(ranges["blood_glucose_level"][0]),
            max_value=float(ranges["blood_glucose_level"][1]),
            value=float(
                min(max(120, ranges["blood_glucose_level"][0]), ranges["blood_glucose_level"][1])
            ),
            step=1.0,
        )

    choice = st.radio(
        "Decision threshold",
        options=[DEFAULT_THRESHOLD, "recall_at_least_0.90"],
        format_func=lambda value: (
            "Default: validation max-F1"
            if value == DEFAULT_THRESHOLD
            else "Screening: validation recall ≥ 0.90"
        ),
        horizontal=True,
    )
    st.caption(f"Frozen threshold: {model.thresholds_[choice]:.6f}")
    if st.button("Estimate", type="primary"):
        raw_values = {
            "gender": gender,
            "age": age,
            "hypertension": hypertension,
            "heart_disease": heart_disease,
            "smoking_history": smoking_history,
            "bmi": bmi,
            "HbA1c_level": hba1c,
            "blood_glucose_level": glucose,
        }
        result = score_input(pipeline, raw_values, choice)
        st.metric("Estimated diabetes-risk probability", f"{result['probability']:.1%}")
        st.write(f"Chosen threshold: **{result['threshold']:.6f}**")
        st.write(f"Predicted class: **{result['predicted_class']}**")
        st.caption("The probability score is uncalibrated and is not a clinical assessment.")


# Streamlit's script runner executes the file as __main__; ordinary imports stay lightweight.
if __name__ == "__main__":
    _main()
