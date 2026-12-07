"""Read immutable ledgers; generate Tables 3--12 with explicit missing cells.

Paper values are transcribed table cells, not nearby narrative approximations.
No run is selected by measured performance. Ambiguous matches are blocked.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import math
from pathlib import Path

from scripts.evidence_report import eligible_corrected_c, fixed_comparisons, read_rows

ROOT = Path(__file__).resolve().parents[1]
CATALOG = ROOT / "configs" / "paper_tables_3_12.json"
SAMPLER_MAP = {"ProWRAS": "ProWRAS_reimplementation", "LoRAS": "LoRAS_reimplementation",
               "MWMOTE": "MWMOTE_reference", "RWOS": "RWOS_reference"}
METRICS = ("accuracy", "f1", "precision", "recall")
FIELDS = ("paper_table", "track", "model", "reducer", "variant", "seed", "paper_values", "our_values",
          "paper_time", "our_time", "run_key", "status", "note")


def recorded_sampling_skip(row):
    if row.get("track") != "heart" or row.get("status") != "ok" or row.get("sampler") not in ("ProWRAS_reimplementation", "LoRAS_reimplementation"):
        return False
    try:
        before, after = (json.loads(row.get(field) or "null") for field in ("class_counts_before", "class_counts_after"))
        return (isinstance(before, list) and len(before) == 2 and all(isinstance(n, int) and n > 0 for n in before)
                and before == after and abs(before[0] - before[1]) / max(before) <= .01)
    except (ValueError, TypeError):
        return False


def normal_status(row):
    return {"ok": "ok", "failed": "failed", "unavailable": "blocked", "started": "blocked",
            "interrupted": "blocked"}.get(row.get("status"), "blocked")


def value_tuple(row):
    values = []
    for name in METRICS:
        value = float(row.get("f1_binary", row.get("f1", "")) if name == "f1" else row.get(name, ""))
        if not math.isfinite(value) or not 0 <= value <= 1:
            raise ValueError("Invalid metric")
        values.append(f"{100 * value:.4f}%")
    return " / ".join(values)


def match_result(paper, variant, matches, markers=(), seed=42, note=""):
    result = {"paper_table": paper["table"], "track": paper["track"], "model": paper["model"],
              "reducer": paper["reducer"], "variant": variant, "seed": seed,
              "paper_values": " / ".join(f"{paper[m]}%" for m in METRICS),
              "paper_time": paper["execution_time"], "our_values": "not run", "our_time": "not run",
              "run_key": "", "status": "missing", "note": note}
    if len(matches) > 1:
        result.update(status="blocked", note=note + "; ambiguous repeated configuration, no best-score selection",
                      run_key="; ".join(r.get("run_key", "") for r in matches))
    elif matches:
        row = matches[0]
        status = normal_status(row)
        result.update(status=status, run_key=row.get("run_key", ""))
        if status == "ok":
            try:
                result["our_values"] = value_tuple(row)
                result["our_time"] = row.get("fit_seconds", row.get("train_seconds", "not recorded"))
            except (ValueError, TypeError):
                result.update(status="blocked", our_values="not run", note=note + "; missing/nonfinite metrics")
        elif status == "failed":
            result["our_values"] = "failed"
        result["note"] += ("; " + row["error"]) if row.get("error") else ""
        if recorded_sampling_skip(row):
            result["note"] += "; sampling was skipped by the near-balanced policy; unchanged class counts; no evidence of sampling benefit"
    elif markers:
        result.update(status="blocked", run_key="; ".join(markers), note=note + "; pre-fit marker without terminal result")
    return result


def marker_keys(root, directory):
    keys = []
    for path in sorted((root / "results" / directory).glob("*.json")):
        try:
            keys.append(json.loads(path.read_text())["run_key"])
        except (ValueError, KeyError, TypeError):
            keys.append(f"unreadable marker {path.name}")
    return keys


def tuning_marker_keys(root, track, model):
    keys = []
    for path in sorted((root / "results" / "tuning_final_attempts").glob("*.json")):
        try:
            row = json.loads(path.read_text())
            if row.get("track") == track and row.get("model") == model:
                keys.append(row["run_key"])
        except (ValueError, KeyError, TypeError):
            continue  # master_audit reports malformed markers without assigning a model
    return keys


def build(root=ROOT, catalog_path=None):
    catalog = json.loads((catalog_path or CATALOG).read_text())
    ledgers = {name: read_rows(root / "results" / f"{name}.csv") for name in
               ("component_experiments", "all_runs", "heart_experiments", "paper_protocol_replication", "tuning_results", "external_validation", "extension_results")}
    attempts = {name: marker_keys(root, name) for name in ("component_attempts", "paper_protocol_attempts", "tuning_final_attempts")}
    records = []
    for paper in catalog["rows"]:
        table, track, reducer, published_model = paper["table"], paper["track"], paper["reducer"], paper["model"]
        sampler = SAMPLER_MAP.get(paper["sampler"], paper["sampler"])
        model = "LogitBoost_true" if published_model == "LogitBoost" else published_model
        notes = "similar configuration, not exact replication; split/parameters may differ"
        if sampler.endswith("_reimplementation"):
            notes += "; re-implementation, not reference code"
        if model == "PaRSEL":
            notes += "; our primary comparison uses labelled surrogate meta-learner"
        if track == "heart":
            notes += "; source size differs; sampling status requires recorded class counts"
        if table == 4:
            matches = [r for r in ledgers["tuning_results"] if r.get("track") == track and r.get("model") == model
                       and r.get("sampler") == sampler and r.get("reducer") == reducer]
            records.append(match_result(paper, "training_CV_selected", matches,
                                        tuning_marker_keys(root, track, model), note=notes + "; only selected candidate is test-scored"))
            continue
        matches = [r for r in ledgers["component_experiments"] if r.get("track") == track and r.get("model") == model
                   and r.get("sampler") == sampler and r.get("reducer") == reducer and str(r.get("seed")) == "42"
                   and (model != "PaRSEL" or (r.get("meta") == "LogitBoost_surrogate" and json.loads(r.get("bases") or "[]") == ["PAC", "Ridge", "SGD", "XGBoost"]))]
        prefix = f"COMPONENT:{track}:"
        suffix = f":{model}:{sampler}:{reducer}:LogitBoost_surrogate:PAC,Ridge,SGD,XGBoost:seed42:"
        blocked = [k for k in attempts["component_attempts"] if k.startswith(prefix) and suffix in k]
        records.append(match_result(paper, "grouped_components", matches, blocked, note=notes))
        if model == "PaRSEL":
            true_matches = [r for r in ledgers["component_experiments"] if r.get("track") == track and r.get("model") == model
                            and r.get("sampler") == sampler and r.get("reducer") == reducer and str(r.get("seed")) == "42"
                            and r.get("meta") == "LogitBoost_true" and json.loads(r.get("bases") or "[]") == ["PAC", "Ridge", "SGD", "XGBoost"]]
            true_suffix = suffix.replace(":LogitBoost_surrogate:", ":LogitBoost_true:")
            records.append(match_result(paper, "grouped_true_meta", true_matches,
                                        [k for k in attempts["component_attempts"] if k.startswith(prefix) and true_suffix in k],
                                        note=notes.replace("labelled surrogate meta-learner", "true LogitBoost meta-learner")))
        # Historical comparisons are separate rows; never fill a new component
        # cell with a different sampler, implementation, split or tuned setting.
        historical_model = "LogitBoost_surrogate" if published_model == "LogitBoost" else published_model
        if track == "diabetes":
            key = f"phase1:paper_faithful:{paper['sampler']}:{reducer}:{historical_model}:42"
            old = [r for r in ledgers["all_runs"] if r.get("run_key") == key]
        else:
            old = [r for r in ledgers["heart_experiments"] if r.get("model") == historical_model and r.get("sampler") == paper["sampler"]
                   and r.get("reducer") == reducer and r.get("record_type") == "paper_style"]
        records.append(match_result(paper, "historical_comparison", old, note="historical split/implementation; not certified under all new fold rules; surrogate is not true LogitBoost"))
        if paper["sampler"] in ("ROS", "SMOTE", "ADASYN"):
            for seed in (42, 0, 1, 2):
                for variant in ("A_literal_reduce_first", "C_fully_group_safe"):
                    prefix = f"paper_protocol:{track}:{variant}:seed{seed}:{paper['sampler']}:{reducer}:{historical_model}:"
                    found = [r for r in ledgers["paper_protocol_replication"] if r.get("run_key", "").startswith(prefix)]
                    entry = match_result(paper, variant, found, [k for k in attempts["paper_protocol_attempts"] if k.startswith(prefix)], seed,
                                         "paper protocol - not a valid generalisation estimate" if variant.startswith("A_") else "corrected grouped C; requires valid provenance")
                    if entry["status"] == "ok" and variant.startswith("C_") and not eligible_corrected_c(found[0]):
                        entry.update(status="blocked", our_values="not run", note="C provenance is inconsistent")
                    records.append(entry)
    return catalog, ledgers, records


def markdown(records):
    lines = ["Values: accuracy / F1 / precision / recall. Our F1 is binary; the paper's averaging conventions are not fully specified. Paper times are raw printed strings; our fit timers and hardware differ.", "",
             "| Model | Reducer | Variant | Seed | Paper (%) | Ours (%) | Paper time | Our seconds | Status | Run key | Note |",
             "|---|---|---|---:|---|---|---|---|---|---|---|"]
    for row in records:
        values = [row[name] for name in ("model", "reducer", "variant", "seed", "paper_values", "our_values", "paper_time", "our_time", "status", "run_key", "note")]
        lines.append("| " + " | ".join(str(v).replace("|", "\\|").replace("\n", " ") for v in values) + " |")
    return "\n".join(lines)


def write_outputs(root=ROOT, catalog_path=None):
    catalog, ledgers, records = build(root, catalog_path)
    output = root / "docs" / "generated"
    output.mkdir(parents=True, exist_ok=True)
    source = root / catalog["source"]
    if source.exists() and hashlib.sha256(source.read_bytes()).hexdigest() != catalog["source_sha256"]:
        raise ValueError("Paper PDF no longer matches the transcription source")
    for table in range(3, 13):
        selected = [r for r in records if r["paper_table"] == table]
        with (output / f"paper_table_{table:02}.csv").open("w", newline="") as stream:
            writer = csv.DictWriter(stream, fieldnames=FIELDS, lineterminator="\n")
            writer.writeheader(); writer.writerows(selected)
        (output / f"paper_table_{table:02}.md").write_text(f"# Paper Table {table}: evidence comparison\n\n" + markdown(selected) + "\n")
    summary = {"paper_source_sha256": catalog["source_sha256"], "rows": records,
               "e3_results": [r for r in ledgers["component_experiments"] if r.get("model") in ("LightGBM", "CatBoost")
                              or any(name in r.get("bases", "") for name in ("LightGBM", "CatBoost"))],
               "protocol_comparisons": fixed_comparisons(ledgers["paper_protocol_replication"]),
               "tuning_results": ledgers["tuning_results"], "external_results": ledgers["external_validation"],
               "historical_final_results": [r for r in ledgers["extension_results"] + ledgers["heart_experiments"] if r.get("status") == "ok" and r.get("run_key") in (
                   "FINAL:test:max_f1:SMOTE:LogitBoost_style", "HEART:FINAL_TEST:max_f1:LogitBoost_surrogate:RFE:seed42")],
               "source_hashes": {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in (root / "results").glob("*.csv") if p.name in {f"{n}.csv" for n in ledgers}}}
    fields = ("run_key", "track", "model", "bases", "meta", "sampler", "reducer", "status", "accuracy", "roc_auc", "fit_seconds", "error")
    with (output / "e3_components.csv").open("w", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields, extrasaction="ignore", lineterminator="\n")
        writer.writeheader()
        writer.writerows(summary["e3_results"])
    (output / "paper_comparison.json").write_text(json.dumps(summary, indent=2) + "\n")
    return summary


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--refresh", action="store_true", help="Also refresh report, heart review and HTML slides")
    parser.add_argument("--word", type=Path, help="Optional Word export; requires python-docx")
    args = parser.parse_args()
    summary = write_outputs()
    if args.refresh:
        from scripts.refresh_reports import refresh
        refresh(ROOT, summary)
    if args.word:
        from scripts.export_word import export
        export(ROOT / "docs" / "final_report.md", args.word)
    print("Generated evidence comparisons for paper Tables 3-12; missing cells remain not run.")


if __name__ == "__main__":
    main()
