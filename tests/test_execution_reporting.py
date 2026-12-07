import csv
import hashlib

import pytest

from scripts import final_status, refresh_reports, run_queue
from scripts.execute_master import ORDER, commit_paths, consecutive_failures
from scripts.export_deliverables import markdown_html


def ledger(root, records):
    path = root / "results" / "component_experiments.csv"
    path.parent.mkdir(exist_ok=True)
    with path.open("w", newline="") as stream:
        writer = csv.DictWriter(stream, list(records[0]))
        writer.writeheader()
        writer.writerows(records)
    return path


def test_integrity_rejects_prefix_edits_and_new_duplicates(tmp_path):
    path = ledger(tmp_path, [{"run_key": "existing", "status": "ok"}])
    baseline = final_status.snapshot(tmp_path)
    with path.open("a") as stream:
        stream.write("new,failed\n")
    assert final_status.integrity(tmp_path, baseline) == []
    with path.open("a") as stream:
        stream.write("new,ok\n")
    assert "new duplicate" in str(final_status.integrity(tmp_path, baseline))
    path.write_text(path.read_text().replace("existing", "tampered"))
    assert "evidence bytes changed" in str(final_status.integrity(tmp_path, baseline))


def test_integrity_preserves_legacy_duplicates_and_rejects_partial_csv(tmp_path):
    path = ledger(tmp_path, [{"run_key": "legacy", "status": "ok"}] * 2)
    baseline = final_status.snapshot(tmp_path)
    assert final_status.integrity(tmp_path, baseline) == []
    with path.open("a") as stream:
        stream.write("incomplete")
    assert "corrupt ledger" in str(final_status.integrity(tmp_path, baseline))


def test_honest_inventory_excludes_diagnostic_protocol_and_failed_rows(tmp_path):
    base = {"run_key": "good", "status": "ok", "split_protocol": "fully_group_safe", "test_predictor_overlap_rows": "0", "accuracy": ".60", "track": "heart"}
    ledger(tmp_path, [base, dict(base, run_key="leaky", split_protocol="paper_random_reduce_first", accuracy=".99"), dict(base, run_key="bad", status="failed", accuracy="1")])
    assert [r["run_key"] for r in final_status.qualified(tmp_path)] == ["good"]
    assert final_status.maximum(final_status.qualified(tmp_path), "accuracy")["run_key"] == "good"


def test_wall_budget_does_not_claim_a_cell_or_write_a_result(tmp_path, monkeypatch):
    monkeypatch.setattr(run_queue, "ROOT", tmp_path)
    monkeypatch.setattr(run_queue, "source_hash", lambda track: "synthetic")
    cell = run_queue.Cell("J7", "heart")
    assert run_queue.run([cell], max_wall_seconds=1) == 2
    assert not run_queue.marker_path(cell).exists()
    assert not run_queue.ledger_path(cell).exists()


def test_track_filter_and_budget_cli_validation():
    selected = run_queue.selected(run_queue.plan(), only="J7", track="diabetes")
    assert len(selected) == 160 and {c.track for c in selected} == {"diabetes"}
    with pytest.raises(SystemExit):
        run_queue.main(["--run", "--only", "J2", "--max-wall-seconds", "10"])


def test_markdown_pdf_html_preserves_table_cells():
    content = markdown_html("<!-- GENERATED-HIDDEN -->\n# Synthetic\n\n| Run | Score |\n|---|---|\n| key | not run |\n")
    assert "<table>" in content and "not run" in content and "A4 landscape" in content
    assert "GENERATED-HIDDEN" not in content
    assert hashlib.sha256(content.encode()).digest()


def test_master_policy_resets_on_success_and_stops_after_three_failures():
    failures = 0
    for _ in range(3):
        failures = consecutive_failures(failures, False)
    assert failures == 3
    assert consecutive_failures(failures, True) == 0


def test_commit_allowlist_excludes_source_data_archives_and_caches():
    paths = commit_paths()
    assert paths and "scripts/run_queue.py" in paths
    assert all(not p.endswith(".zip") and "__pycache__" not in p and not p.startswith(".venv") for p in paths)
    assert not {"results/config.json", "cardio_train.csv", "diabetes_prediction_dataset.csv"} & set(paths)


def test_remaining_queue_and_master_prioritise_protocol_before_grid():
    expected = ("J6", "J4", "J8", "J5", "J7", "J9")
    assert ORDER[2:] == expected
    actual = tuple(dict.fromkeys(c.job for c in run_queue.plan() if c.job not in ("J1", "J2", "J3")))
    assert actual == expected


def test_heart_skip_claim_requires_recorded_unchanged_near_balanced_counts(tmp_path):
    row = {"run_key": "synthetic:heart", "track": "heart", "model": "PaRSEL", "sampler": "ProWRAS_reimplementation",
           "status": "ok", "accuracy": ".729", "roc_auc": ".789", "split_protocol": "fully_group_safe", "test_predictor_overlap_rows": "0",
           "class_counts_before": "[50, 50]", "class_counts_after": "[50, 50]"}
    path = ledger(tmp_path, [row])
    before = path.read_bytes()
    text = refresh_reports.heart_interpretation(tmp_path)
    assert "**skipped sampling**" in text and "no evidence of a ProWRAS or LoRAS sampling benefit" in text
    assert "No eligible saved heart result reached 95% or 98%" in text
    assert path.read_bytes() == before
    ledger(tmp_path, [dict(row, class_counts_before="[70, 30]", class_counts_after="[70, 70]")])
    assert "**skipped sampling**" not in refresh_reports.heart_interpretation(tmp_path)


def test_heart_skip_claim_is_not_invented_from_missing_counts(tmp_path):
    ledger(tmp_path, [{"run_key": "synthetic:no-counts", "track": "heart", "sampler": "LoRAS_reimplementation", "status": "ok"}])
    assert "no sampling-skip claim can be verified" in refresh_reports.heart_interpretation(tmp_path)
