"""Tiny synthetic tuning checks; no project test set is fitted or scored."""
import copy
import json

import numpy as np
import pandas as pd
import pytest

from scripts import training_search as search


def dataset():
    rng = np.random.RandomState(4)
    X = pd.DataFrame({"age": np.repeat(np.arange(30) + 25, 2), "gender": "Female", "smoking_history": "never",
                      "bmi": np.repeat(rng.uniform(20, 32, 30), 2), "blood_glucose_level": np.repeat(rng.uniform(80, 180, 30), 2),
                      "HbA1c_level": 5.0, "hypertension": 0, "heart_disease": 0})
    return X, np.tile([0, 1], 30)


@pytest.fixture
def setup(tmp_path, monkeypatch):
    config, _ = search.load_config()
    config.update(cv_folds=2, stack_oof_folds=2, sampler="ROS", reducer="none")
    config["candidates"] = [{"id": f"tiny{i}", "model": "LogitBoost_true", "parameters": {"n_estimators": 2, "learning_rate": rate}} for i, rate in enumerate([0.3, 0.5])]
    config["budget"].update(candidates_per_track=2, cv_fits_per_track=4)
    path = tmp_path / "search.json"
    path.write_text(json.dumps(config))
    (tmp_path / "data").mkdir()
    (tmp_path / "data" / "diabetes_prediction_dataset.csv").write_text("synthetic source")
    X, y = dataset()
    monkeypatch.setattr(search, "load_partitions", lambda *args: (X, y, X.head(8).copy(), y[:8]))
    return tmp_path, path, config, X, y


def test_frozen_budget_rejects_drift(setup):
    _, path, _, _, _ = setup
    c = json.loads(path.read_text())
    c["budget"]["cv_fits_per_track"] += 1
    path.write_text(json.dumps(c))
    with pytest.raises(ValueError, match="frozen"):
        search.load_config(path)


@pytest.mark.parametrize("status", ["ok", "failed"])
def test_terminal_search_status_retains_outcome_for_supervisor(setup, status):
    from scripts.run_queue import append_csv
    root, path, _, _, _ = setup
    logical = search.identity(root, "diabetes", path)
    key = logical + ":search_v1"
    append_csv(root / "results" / "tuning_results.csv", search.FINAL_FIELDS,
               {"identity": logical, "run_key": key, "status": status})
    state, reason = search.workflow_state(root, "diabetes", config_path=path)
    assert state == "done" and f"terminal {status}: {key}" in reason


def test_group_folds_keep_duplicate_predictors_and_conflicting_labels_together(setup):
    _, _, _, X, y = setup
    for fit, valid in search.grouped_folds(X, y, 3, 42):
        assert not set(X.iloc[fit].age) & set(X.iloc[valid].age)


def test_tuning_resume_uses_cv_only_and_final_test_exactly_once(setup, monkeypatch):
    from scripts import hard_timeout
    from scripts.run_queue import rows
    root, path, _config, _X, _y = setup
    calls = []

    def timed(function, *args, timeout_seconds):
        assert (root / "results" / "tuning_manifests").exists()
        assert timeout_seconds == 600
        calls.append(function.__name__)
        if function is search.cv_fit:
            assert len(rows(root / "results" / "tuning_cv.csv")) < 4
        else:
            assert len(rows(root / "results" / "tuning_cv.csv")) == 4
            assert list((root / "results" / "tuning_final_attempts").glob("*.json"))
        return function(*args)

    monkeypatch.setattr(hard_timeout, "run_with_hard_timeout", timed)
    assert search.run(root, "diabetes", config_path=path) == 0
    assert calls.count("cv_fit") == 4 and calls.count("final_fit") == 1
    assert search.run(root, "diabetes", retry="new_version", config_path=path) == 0
    assert len(calls) == 5
    result = rows(root / "results" / "tuning_results.csv")[0]
    assert result["selected_candidate"] == "tiny0"  # equal CV values: frozen order, never test score
    assert len(json.loads(result["cv_run_keys"])) == 2


def test_interrupted_cv_fold_blocks_until_new_key_and_completed_folds_are_reused(setup, monkeypatch):
    from scripts import hard_timeout
    from scripts.run_queue import rows
    root, path, _, _, _ = setup
    counter = 0

    def interrupted(function, *args, timeout_seconds):
        nonlocal counter
        counter += 1
        if counter == 2:
            raise KeyboardInterrupt
        return function(*args)

    monkeypatch.setattr(hard_timeout, "run_with_hard_timeout", interrupted)
    with pytest.raises(KeyboardInterrupt):
        search.run(root, "diabetes", config_path=path)
    assert len(rows(root / "results" / "tuning_cv.csv")) == 1
    assert search.workflow_state(root, "diabetes", config_path=path)[0] == "blocked"
    assert not list((root / "results" / "tuning_final_attempts").glob("*.json"))
    monkeypatch.setattr(hard_timeout, "run_with_hard_timeout", lambda function, *args, **kwargs: function(*args))
    assert search.run(root, "diabetes", retry="recovery", config_path=path) == 0
    assert len(rows(root / "results" / "tuning_cv.csv")) == 4
    assert len(list((root / "results" / "tuning_cv_attempts").glob("*.json"))) == 5


def test_selection_ignores_unrelated_test_rows_and_excludes_failed_candidates(setup):
    _, _, config, _, _ = setup
    records = []
    for candidate in config["candidates"]:
        for fold in range(2):
            records.append({"identity": f"s:cv:{candidate['id']}:fold{fold}", "status": "ok", "metric": "0.6", "run_key": str(len(records))})
    original = copy.deepcopy(records)
    records += [{"identity": "s", "accuracy": "1.0", "status": "ok", "metric": "100"}]
    assert search.select_candidate(config, records, "s")[1]["id"] == "tiny0"
    original[0]["status"] = "failed"
    assert search.select_candidate(config, original, "s")[1]["id"] == "tiny1"


def test_nested_stack_refits_transform_and_sampler_in_grouped_training_folds(setup, monkeypatch):
    from sklearn.tree import DecisionTreeClassifier

    from scripts import paper_protocol_replication, run_experiments
    _, _, config, X, y = setup
    fits, samples = [], []
    original_transform = search.transform_pair

    def track_transform(track, train, labels, evaluation, reducer, seed):
        fits.append(set(train.age))
        if len(train) != len(X):
            assert not set(train.age) & set(evaluation.age)
        return original_transform(track, train, labels, evaluation, reducer, seed)

    def sample(name, values, labels, seed):
        samples.append(len(labels))
        return values, labels

    monkeypatch.setattr(search, "transform_pair", track_transform)
    monkeypatch.setattr(paper_protocol_replication, "_sample", sample)
    monkeypatch.setattr(run_experiments, "make_model", lambda *args: DecisionTreeClassifier(max_depth=1, random_state=42))
    c = {"id": "stack", "model": "PaRSEL", "meta": "LogitBoost_true"}
    score = search.fit_predict("diabetes", X, y, X.head(4), c, config)
    assert len(score) == 4 and len(fits) == len(samples) == 3


def test_final_interrupt_has_a_distinct_marker_and_does_not_repeat_cv(setup, monkeypatch):
    from scripts import hard_timeout
    from scripts.run_queue import rows
    root, path, _, _, _ = setup

    def interrupt_final(function, *args, **kwargs):
        if function is search.final_fit:
            raise KeyboardInterrupt
        return function(*args)

    monkeypatch.setattr(hard_timeout, "run_with_hard_timeout", interrupt_final)
    with pytest.raises(KeyboardInterrupt):
        search.run(root, "diabetes", config_path=path)
    assert len(rows(root / "results" / "tuning_cv.csv")) == 4
    assert search.workflow_state(root, "diabetes", config_path=path)[0] == "blocked"
    assert not (root / "results" / "tuning_results.csv").exists()
    calls = []

    def resume(function, *args, **kwargs):
        calls.append(function.__name__)
        return function(*args)

    monkeypatch.setattr(hard_timeout, "run_with_hard_timeout", resume)
    assert search.run(root, "diabetes", retry="final_recovery", config_path=path) == 0
    assert calls == ["final_fit"]
    assert len(list((root / "results" / "tuning_final_attempts").glob("*.json"))) == 2


def test_resume_rejects_code_drift_before_mixing_cv_checkpoints(setup, monkeypatch):
    from scripts import hard_timeout
    root, path, _, _, _ = setup
    monkeypatch.setattr(hard_timeout, "run_with_hard_timeout", lambda *args, **kwargs: (_ for _ in ()).throw(KeyboardInterrupt()))
    with pytest.raises(KeyboardInterrupt):
        search.run(root, "diabetes", config_path=path)
    monkeypatch.setattr(search, "code_digest", lambda: "different-code")
    with pytest.raises(ValueError, match="manifest/environment"):
        search.run(root, "diabetes", retry="recovery", config_path=path)
