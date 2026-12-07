"""Partial-ledger report generation with explicit provenance and no fitting."""
import csv
import hashlib
import json

import pytest

from scripts import paper_comparison as comparison
from scripts import refresh_reports


def write(path, records):
    path.parent.mkdir(parents=True, exist_ok=True)
    fields = list(dict.fromkeys(key for row in records for key in row))
    with path.open("w", newline="") as stream:
        writer = csv.DictWriter(stream, fields)
        writer.writeheader(); writer.writerows(records)


def example(**extra):
    return {"run_key": "synthetic:component", "track": "diabetes", "model": "PAC", "sampler": "ROS",
            "reducer": "none", "seed": "42", "status": "ok", "accuracy": "0.51", "f1_binary": "0.42",
            "precision": "0.45", "recall": "0.39", "fit_seconds": "1.0", **extra}


def test_paper_catalog_preserves_source_table_values_and_oddities():
    catalog = json.loads(comparison.CATALOG.read_text())
    assert len(catalog["rows"]) == 204
    pdf = comparison.ROOT / catalog["source"]
    assert hashlib.sha256(pdf.read_bytes()).hexdigest() == catalog["source_sha256"]
    find = lambda table, model, reducer: next(r for r in catalog["rows"] if (r["table"],r["model"],r["reducer"]) == (table,model,reducer))
    assert find(3,"PaRSEL","none")["precision"] == 93
    assert find(9,"PAC","RFE")["execution_time"] == "27 min"
    assert find(11,"LogitBoost","none")["execution_time"] == "49 se3c"


def test_partial_ledgers_have_all_paper_tables_and_not_run_cells(tmp_path):
    _, _, rows = comparison.build(tmp_path)
    assert {r["paper_table"] for r in rows} == set(range(3,13))
    assert all(r["status"] == "missing" and r["our_values"] == "not run" for r in rows)
    summary = comparison.write_outputs(tmp_path)
    assert len(list((tmp_path / "docs" / "generated").glob("paper_table_*.csv"))) == 10
    assert summary["external_results"] == []


def test_actual_run_key_and_metrics_are_kept_and_duplicates_blocked(tmp_path):
    path = tmp_path / "results" / "component_experiments.csv"
    write(path, [example()])
    before = path.read_bytes()
    _, _, rows = comparison.build(tmp_path)
    chosen = next(r for r in rows if r["paper_table"] == 6 and r["variant"] == "grouped_components" and r["model"] == "PAC" and r["reducer"] == "none")
    assert chosen["status"] == "ok" and chosen["run_key"] == "synthetic:component"
    assert chosen["our_values"].startswith("51.0000%")
    assert path.read_bytes() == before
    write(path, [example(), example(run_key="synthetic:later",accuracy="0.99")])
    _, _, rows = comparison.build(tmp_path)
    chosen = next(r for r in rows if r["paper_table"] == 6 and r["variant"] == "grouped_components" and r["model"] == "PAC" and r["reducer"] == "none")
    assert chosen["status"] == "blocked" and chosen["our_values"] == "not run"


def test_failed_and_blocked_marker_statuses_are_not_performance(tmp_path):
    write(tmp_path / "results" / "component_experiments.csv", [example(status="failed",error="synthetic timeout")])
    directory = tmp_path / "results" / "component_attempts"
    directory.mkdir()
    key = "COMPONENT:diabetes:synthetic:XGBoost:ROS:none:LogitBoost_surrogate:PAC,Ridge,SGD,XGBoost:seed42:components_v1"
    (directory / "attempt.json").write_text(json.dumps({"run_key": key}))
    _, _, rows = comparison.build(tmp_path)
    primary = [r for r in rows if r["paper_table"] == 6 and r["variant"] == "grouped_components" and r["reducer"] == "none"]
    assert next(r for r in primary if r["model"] == "PAC")["status"] == "failed"
    assert next(r for r in primary if r["model"] == "XGBoost")["status"] == "blocked"


def test_refresh_is_idempotent_and_planned_evaluation_requires_a_row(tmp_path):
    docs = tmp_path / "docs"
    docs.mkdir()
    (docs / "final_report.md").write_text("# Historical report\n\nFrozen historical content.\n")
    summary = comparison.write_outputs(tmp_path)
    refresh_reports.refresh(tmp_path, summary)
    once = (docs / "final_report.md").read_text()
    refresh_reports.refresh(tmp_path, summary)
    assert once == (docs / "final_report.md").read_text()
    slides = (tmp_path / "presentation_pack" / "slides" / "presentation.html").read_text()
    assert "planned — not run" in slides and "not run" in slides
    assert "Paper Table 12" in slides and "paper protocol - not a valid generalisation estimate" in slides
    write(tmp_path / "results" / "component_experiments.csv", [example(model="LightGBM")])
    summary = comparison.write_outputs(tmp_path)
    statuses = refresh_reports.current_status(tmp_path, summary)
    assert statuses["E3 evaluation"] == "recorded evidence: ok=1"
    assert statuses["E8 shared-feature evaluation"] == "planned — not run"


def test_word_export_fails_actionably_without_optional_dependency(tmp_path, monkeypatch):
    import sys

    from scripts.export_word import export
    monkeypatch.setitem(sys.modules, "docx", None)
    source = tmp_path / "report.md"
    source.write_text("# Synthetic report")
    with pytest.raises(RuntimeError, match="python-docx"):
        export(source, tmp_path / "report.docx")
    assert not (tmp_path / "report.docx").exists()


def test_tuning_marker_blocks_only_the_selected_model_slot(tmp_path):
    directory = tmp_path / "results" / "tuning_final_attempts"
    directory.mkdir(parents=True)
    (directory / "final.json").write_text(json.dumps({"run_key": "TUNED:diabetes:synthetic:search:v1", "track": "diabetes", "model": "XGBoost"}))
    _, _, rows = comparison.build(tmp_path)
    table = [r for r in rows if r["paper_table"] == 4]
    assert next(r for r in table if r["model"] == "XGBoost")["status"] == "blocked"
    assert next(r for r in table if r["model"] == "PAC")["status"] == "missing"


def test_e3_results_remain_separate_and_partial_in_generated_outputs(tmp_path):
    path = tmp_path / "results" / "component_experiments.csv"
    write(path, [example(model="PaRSEL", bases='["PAC", "Ridge", "SGD", "XGBoost", "LightGBM"]'),
                 example(run_key="synthetic:cat", model="CatBoost", status="failed", error="synthetic timeout")])
    summary = comparison.write_outputs(tmp_path)
    assert len(summary["e3_results"]) == 2
    with (tmp_path / "docs" / "generated" / "e3_components.csv").open() as stream:
        assert len(list(csv.DictReader(stream))) == 2
    table = refresh_reports.e3_table(summary)
    assert "synthetic:component" in table and "synthetic:cat" in table and "not run" in table
    deck = refresh_reports.slides(tmp_path, summary, refresh_reports.current_status(tmp_path, summary))
    assert "E3: recorded expanded" in deck and "synthetic:component" in deck
