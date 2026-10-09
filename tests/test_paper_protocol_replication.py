import numpy as np
import pandas as pd

from scripts.paper_protocol_replication import (
    _indices,
    _overlap_count,
    _sample,
    load_heart,
)


def test_random_split_and_predictor_overlap_are_row_based():
    features = pd.DataFrame({"x": [0, 0, 1, 1, 2, 3]})
    y = np.array([0, 0, 0, 1, 1, 1])
    train, test = _indices(y, features, 42, "paper_random_split")
    overlap = _overlap_count(features, train, test)
    train_values = set(features.iloc[train].x)
    expected = sum(value in train_values for value in features.iloc[test].x)
    assert overlap == expected
    assert len(train) + len(test) == len(features)


def test_heart_cleaning_is_a_distinct_derived_frame():
    raw, features, target = load_heart(False)
    clean, clean_features, clean_target = load_heart(True)
    assert len(raw) == 70_000
    assert len(clean) == 68_622
    assert features == clean_features
    assert target == clean_target == "cardio"
    assert not bool(raw.height.between(100, 250).all())
    assert clean.height.between(100, 250).all()
    assert clean.weight.between(20, 300).all()
    assert clean.ap_hi.between(60, 250).all()
    assert clean.ap_lo.between(30, 150).all()
    assert clean.ap_lo.lt(clean.ap_hi).all()


def test_near_balanced_heart_sampler_is_a_noop():
    features = np.arange(200, dtype=float).reshape(100, 2)
    labels = np.array([0] * 50 + [1] * 50)
    sampled_X, sampled_y = _sample("ADASYN", features, labels, 42)
    assert sampled_X is features
    assert sampled_y is labels
