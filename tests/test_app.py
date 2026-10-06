"""Check that the demo passes untouched raw columns through the saved model."""

from __future__ import annotations

import importlib.util
import sys
from pathlib import Path

import joblib
import pandas as pd
import pytest

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def load_app_module():
    spec = importlib.util.spec_from_file_location("app", ROOT / "app.py")
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_app_module_imports_without_streamlit_side_effects():
    app_module = load_app_module()
    assert callable(app_module.score_input)
    assert callable(app_module.score_heart_input)


def test_demo_score_matches_pipeline_on_saved_test_rows():
    app_module = load_app_module()
    pipeline = joblib.load(ROOT / "models" / "final_model.joblib")
    rows = pd.read_csv(ROOT / "tests" / "fixtures" / "demo_test_rows.csv")
    direct = pipeline.predict_proba(rows)[:, 1]
    through_app = [
        app_module.score_input(pipeline, row.to_dict())["probability"] for _, row in rows.iterrows()
    ]
    assert len(rows) == 20
    assert through_app == pytest.approx(direct.tolist(), abs=0.0)


def test_heart_demo_score_matches_pipeline_on_saved_test_rows():
    app_module = load_app_module()
    pipeline = joblib.load(ROOT / "models" / "heart_pipeline.joblib")
    rows = pd.read_csv(ROOT / "splits" / "heart_cardio_demo_test_rows.csv")
    features = [
        "age", "gender", "height", "weight", "ap_hi", "ap_lo", "cholesterol",
        "gluc", "smoke", "alco", "active",
    ]
    direct = pipeline.predict_proba(rows[features])[:, 1]
    through_app = [
        app_module.score_heart_input(pipeline, row[features].to_dict())["probability"]
        for _, row in rows.iterrows()
    ]
    assert len(rows) == 20
    assert through_app == pytest.approx(direct.tolist(), abs=0.0)
