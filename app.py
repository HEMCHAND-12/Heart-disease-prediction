"""Streamlit demo for the frozen diabetes and heart educational models."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import pandas as pd

ROOT = Path(__file__).resolve().parent
MODEL_PATH = ROOT / "models" / "final_model.joblib"
CARD_PATH = ROOT / "models" / "final_model_card.json"
HEART_MODEL_PATH = ROOT / "models" / "heart_pipeline.joblib"
HEART_CARD_PATH = ROOT / "models" / "heart_model_card.json"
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


def score_heart_input(
    pipeline: Any, values: dict[str, Any], threshold_name: str = DEFAULT_THRESHOLD
) -> dict[str, Any]:
    """Pass raw heart inputs through the fitted heart pipeline without re-encoding."""
    from scripts.heart_track import FEATURES

    row = pd.DataFrame([{feature: values[feature] for feature in FEATURES}], columns=FEATURES)
    probability = float(pipeline.predict_proba(row)[0, 1])
    if threshold_name not in pipeline.thresholds_:
        raise ValueError(f"Unknown threshold option: {threshold_name}")
    threshold = float(pipeline.thresholds_[threshold_name])
    return {
        "probability": probability,
        "threshold": threshold,
        "predicted_class": int(probability >= threshold),
        "threshold_name": threshold_name,
    }


def _main() -> None:
    import joblib
    import streamlit as st

    st.set_page_config(page_title="PaRSEL risk demo", page_icon="🩺")
    st.title("PaRSEL risk demo")
    st.warning(NOTICE, icon="⚠️")
    choice_model = st.selectbox("Model", ["Diabetes risk", "Heart disease risk"])
    heart = choice_model == "Heart disease risk"
    model_path = HEART_MODEL_PATH if heart else MODEL_PATH
    card_path = HEART_CARD_PATH if heart else CARD_PATH
    if not model_path.is_file() or not card_path.is_file():
        st.error(f"The saved {choice_model.lower()} model is unavailable. Complete its training step first.")
        return
    pipeline = joblib.load(model_path)
    card = json.loads(card_path.read_text(encoding="utf-8"))
    model = pipeline if heart else pipeline.named_steps["parsel"]
    if heart:
        _render_heart(st, pipeline, card)
        return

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


def _render_heart(st: Any, pipeline: Any, card: dict[str, Any]) -> None:
    categories = card["training_input_categories"]
    ranges = card["training_input_ranges"]
    st.subheader("Enter the eleven cardiovascular inputs")
    left, middle, right = st.columns(3)
    with left:
        gender = st.selectbox("Gender", categories["gender"])
        age = st.number_input("Age (years)", min_value=float(ranges["age"][0]), max_value=float(ranges["age"][1]), value=50.0, step=1.0)
        height = st.number_input("Height (cm)", min_value=float(ranges["height"][0]), max_value=float(ranges["height"][1]), value=165.0, step=1.0)
        weight = st.number_input("Weight (kg)", min_value=float(ranges["weight"][0]), max_value=float(ranges["weight"][1]), value=70.0, step=0.5)
    with middle:
        ap_hi = st.number_input("Systolic blood pressure", min_value=float(ranges["ap_hi"][0]), max_value=float(ranges["ap_hi"][1]), value=120.0, step=1.0)
        ap_lo = st.number_input("Diastolic blood pressure", min_value=float(ranges["ap_lo"][0]), max_value=float(ranges["ap_lo"][1]), value=80.0, step=1.0)
        cholesterol = st.selectbox("Cholesterol", categories["cholesterol"])
        glucose = st.selectbox("Glucose", categories["gluc"])
    with right:
        smoking = st.selectbox("Smoking", categories["smoke"], format_func=lambda value: "Yes" if value else "No")
        alcohol = st.selectbox("Alcohol use", categories["alco"], format_func=lambda value: "Yes" if value else "No")
        active = st.selectbox("Physically active", categories["active"], format_func=lambda value: "Yes" if value else "No")
    choice = st.radio(
        "Decision threshold", options=[DEFAULT_THRESHOLD, "recall_at_least_0.90"],
        format_func=lambda value: "Default: validation max-F1" if value == DEFAULT_THRESHOLD else "Screening: validation recall ≥ 0.90",
        horizontal=True,
    )
    st.caption(f"Frozen threshold: {pipeline.thresholds_[choice]:.6f}")
    if st.button("Estimate", type="primary"):
        values = {"age": age, "gender": gender, "height": height, "weight": weight,
            "ap_hi": ap_hi, "ap_lo": ap_lo, "cholesterol": cholesterol, "gluc": glucose,
            "smoke": smoking, "alco": alcohol, "active": active}
        result = score_heart_input(pipeline, values, choice)
        st.metric("Estimated heart-disease risk probability", f"{result['probability']:.1%}")
        st.write(f"Chosen threshold: **{result['threshold']:.6f}**")
        st.write(f"Predicted class: **{result['predicted_class']}**")
        st.caption("The probability score is not a clinical assessment.")


# Streamlit's script runner executes the file as __main__; ordinary imports stay lightweight.
if __name__ == "__main__":
    _main()
