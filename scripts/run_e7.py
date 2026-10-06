"""Generate final-model SHAP plots and subgroup metrics from saved predictions."""

from __future__ import annotations

import json
import time
from pathlib import Path
from typing import Any

import joblib
import numpy as np
import pandas as pd
from sklearn.metrics import f1_score, precision_score, recall_score

from scripts.hard_timeout import failure_reason, run_with_hard_timeout
from scripts.proposed_model import _append_extension, _default_record, extension_completed_run_keys
from scripts.run_experiments import CATEGORICAL, FEATURES, NUMERIC, PAPER_PATHS, RESULTS, TARGET

ROOT = Path(__file__).resolve().parents[1]
MODEL_PATH = ROOT / "models" / "final_model.joblib"
CARD_PATH = ROOT / "models" / "final_model_card.json"
PREDICTIONS_PATH = RESULTS / "final_model_test_predictions.csv"
SAMPLE_PATH = RESULTS / "e7_shap_test_sample.csv"
SUBGROUP_PATH = RESULTS / "e7_subgroup_metrics.csv"
FIGURE_DIR = ROOT / "docs" / "figures"
RUN_KEY = "E7:SHAP:500:final_model"


def _subgroup_metrics(predictions: pd.DataFrame, thresholds: dict[str, float]) -> pd.DataFrame:
    actual = predictions[TARGET].to_numpy(dtype=int)
    scores = predictions["risk_probability"].to_numpy(dtype=float)
    rows = []
    for threshold_name, threshold in thresholds.items():
        partitions: list[tuple[str, str, pd.DataFrame]] = []
        for gender, group in predictions.groupby("gender", dropna=False, sort=True):
            partitions.append(("gender", str(gender), group))
        age_bands = pd.cut(
            predictions["age"],
            bins=[-np.inf, 40, 60, np.inf],
            labels=["under_40", "40_to_59", "60_plus"],
            right=False,
        )
        for age_band, group in predictions.groupby(age_bands, observed=False, sort=True):
            if not group.empty:
                partitions.append(("age_band", str(age_band), group))
        for dimension, group_name, group in partitions:
            positions = predictions.index.get_indexer(group.index)
            y_group = actual[positions]
            score_group = scores[positions]
            predicted = (score_group >= threshold).astype(int)
            positive = y_group == 1
            negative = y_group == 0
            tp = int(np.sum(positive & (predicted == 1)))
            fp = int(np.sum(negative & (predicted == 1)))
            tn = int(np.sum(negative & (predicted == 0)))
            fn = int(np.sum(positive & (predicted == 0)))
            rows.append(
                {
                    "threshold_name": threshold_name,
                    "threshold": float(threshold),
                    "dimension": dimension,
                    "group": group_name,
                    "n": len(group),
                    "positive_n": int(y_group.sum()),
                    "negative_n": int(len(group) - y_group.sum()),
                    "precision": float(precision_score(y_group, predicted, zero_division=0)),
                    "recall": float(recall_score(y_group, predicted, zero_division=0)),
                    "f1": float(f1_score(y_group, predicted, zero_division=0)),
                    "false_positive_rate": float(fp / (fp + tn)) if fp + tn else float("nan"),
                    "tp": tp,
                    "fp": fp,
                    "tn": tn,
                    "fn": fn,
                }
            )
    return pd.DataFrame(rows)


def _numeric_shap_frame(frame: pd.DataFrame, pipeline: Any) -> tuple[pd.DataFrame, list[str]]:
    """Use fitted ordinal codes so SHAP's tabular masker receives numeric values."""
    estimator = pipeline.named_steps["parsel"]
    encoder = estimator.scaled_preprocessor_.named_transformers_["categorical"].named_steps[
        "encoder"
    ]
    categorical_values = encoder.transform(frame[CATEGORICAL].astype(str))
    feature_names = [*NUMERIC, "gender_code", "smoking_history_code"]
    values = np.column_stack([frame[NUMERIC].to_numpy(dtype=float), categorical_values])
    return pd.DataFrame(values, columns=feature_names), feature_names


def run_e7() -> dict[str, Any]:
    if RUN_KEY in extension_completed_run_keys():
        raise RuntimeError(f"E7 run key already exists: {RUN_KEY}")
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    import shap

    pipeline = joblib.load(MODEL_PATH)
    card = json.loads(CARD_PATH.read_text(encoding="utf-8"))
    train = pd.read_csv(PAPER_PATHS["train"], usecols=FEATURES)
    predictions = pd.read_csv(PREDICTIONS_PATH)
    if len(predictions) != 20_001 or len(predictions) < 500:
        raise ValueError("Saved one-time final test prediction file is missing rows")

    thresholds = card["thresholds"]
    subgroup = _subgroup_metrics(predictions, thresholds)
    sample = predictions[FEATURES].sample(n=500, random_state=42).reset_index(drop=True)
    background = train.sample(n=50, random_state=42).reset_index(drop=True)
    shap_sample, feature_names = _numeric_shap_frame(sample, pipeline)
    shap_background, _ = _numeric_shap_frame(background, pipeline)
    masker = shap.maskers.Independent(shap_background, max_samples=len(shap_background))
    estimator = pipeline.named_steps["parsel"]
    encoder = estimator.scaled_preprocessor_.named_transformers_["categorical"].named_steps[
        "encoder"
    ]

    def positive_probability(values: Any) -> np.ndarray:
        matrix = (
            values.to_numpy(dtype=float)
            if isinstance(values, pd.DataFrame)
            else np.asarray(values, dtype=float)
        )
        frame = pd.DataFrame(matrix[:, : len(NUMERIC)], columns=NUMERIC)
        categories = encoder.inverse_transform(matrix[:, len(NUMERIC) :])
        for index, name in enumerate(CATEGORICAL):
            frame[name] = categories[:, index]
        return pipeline.predict_proba(frame[FEATURES])[:, 1]

    direct_scores = pipeline.predict_proba(sample[FEATURES])[:, 1]
    if not np.allclose(positive_probability(shap_sample), direct_scores, atol=1e-12, rtol=0):
        raise AssertionError("SHAP feature encoding changed the saved pipeline output")

    explainer = shap.PermutationExplainer(positive_probability, masker, seed=42)
    explanation = explainer(
        shap_sample,
        max_evals=2 * len(feature_names) + 1,
        silent=True,
    )
    FIGURE_DIR.mkdir(parents=True, exist_ok=True)
    shap.plots.beeswarm(explanation, max_display=len(feature_names), show=False)
    plt.gcf().tight_layout()
    plt.savefig(FIGURE_DIR / "e7_shap_summary.png", dpi=180, bbox_inches="tight")
    plt.close()

    shap.plots.waterfall(explanation[0], max_display=len(feature_names), show=False)
    plt.gcf().tight_layout()
    plt.savefig(FIGURE_DIR / "e7_shap_waterfall.png", dpi=180, bbox_inches="tight")
    plt.close()

    shap.plots.scatter(
        explanation[:, "age"],
        color=explanation[:, "blood_glucose_level"],
        show=False,
    )
    plt.gcf().tight_layout()
    plt.savefig(FIGURE_DIR / "e7_shap_dependence_age.png", dpi=180, bbox_inches="tight")
    plt.close()

    subgroup.to_csv(SUBGROUP_PATH, index=False)
    sample.to_csv(SAMPLE_PATH, index=False)

    summary = _default_record(
        "E7",
        RUN_KEY,
        record_type="shap_and_subgroups",
        model="FinalPaRSEL",
        model_variant="SMOTE_LogitBoost_style",
        sampler="SMOTE",
        threshold=thresholds["max_f1"],
        status="ok",
        error="",
    )
    _append_extension(summary)
    metadata = {
        "method": "SHAP PermutationExplainer on the saved full model pipeline",
        "test_sample_rows": 500,
        "sample_seed": 42,
        "background_rows": 50,
        "background_source": "paper-faithful training split only",
        "max_evals_per_row": 2 * len(feature_names) + 1,
        "explained_output": "uncalibrated positive-class probability score",
        "dependence_feature": "age",
        "interaction_color_feature": "blood_glucose_level",
        "shap_feature_names": feature_names,
        "categorical_feature_encoding": {
            "gender_code": encoder.categories_[0].tolist(),
            "smoking_history_code": encoder.categories_[1].tolist(),
        },
        "subgroup_source": "saved one-time final-model test predictions; no test-set refit or threshold selection",
        "subgroup_thresholds": thresholds,
        "age_bands": ["under_40", "40_to_59", "60_plus"],
        "shap_version": shap.__version__,
        "files": [
            "docs/figures/e7_shap_summary.png",
            "docs/figures/e7_shap_waterfall.png",
            "docs/figures/e7_shap_dependence_age.png",
            "results/e7_shap_test_sample.csv",
            "results/e7_subgroup_metrics.csv",
        ],
    }
    (FIGURE_DIR / "e7_metadata.json").write_text(json.dumps(metadata, indent=2) + "\n")
    return {"metadata": metadata, "subgroups": subgroup.to_dict(orient="records")}


def main() -> None:
    started = time.perf_counter()
    try:
        result = run_with_hard_timeout(run_e7, timeout_seconds=600)
        print(
            json.dumps(
                {"status": "ok", "elapsed_seconds": time.perf_counter() - started, **result},
                indent=2,
            )
        )
    except Exception as error:
        print(f"E7 failed: {failure_reason(error)}")
        raise


if __name__ == "__main__":
    main()
