"""Read-only coverage and matched protocol comparisons from immutable ledgers.

No model is fitted, no missing metric is imputed, and no test score is used to
choose a configuration. Reports retain raw row counts and reject ambiguous
logical configurations rather than selecting their most favorable result.
"""
from __future__ import annotations

import argparse
import csv
import math
from collections import Counter, defaultdict
from itertools import product
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
IDENTITY = ("track", "dataset_variant", "seed", "sampler", "reducer", "model")
MODELS = ("PaRSEL", "PAC", "Ridge", "SGD", "XGBoost", "LogitBoost_surrogate")
REDUCERS = ("none", "RFE", "LDA", "FA")
SAMPLERS = ("SMOTE", "ROS", "ADASYN")
VARIANTS = {
    "legacy": ("paper_protocol_leaky", ("paper_random_split", "paper_reduce_first", "paper_random_reduce_first"), "paper_style_cleaning"),
    "audited_v2": ("audited_v2", ("A_literal_reduce_first", "B_random_train_only", "C_fully_group_safe"), "cleaned_C_fully_group_safe"),
}


def read_rows(path):
    if not path.exists():
        return []
    with path.open(newline="", encoding="utf-8") as stream:
        return list(csv.DictReader(stream))


def identity(row):
    return tuple(str(row.get(field, "")) for field in IDENTITY)


def planned_cells(grid):
    prefix, variants, heart_extra = VARIANTS[grid]
    expected = set()
    for track in ("diabetes", "heart"):
        seeds = ("42", "0", "1", "2") if track == "diabetes" else ("42",)
        names = variants if track == "diabetes" else (*variants, heart_extra)
        for variant, seed, sampler, reducer, model in product(names, seeds, SAMPLERS, REDUCERS, MODELS):
            expected.add((track, f"{prefix}_{track}_{variant}", seed, sampler, reducer, model))
    return expected


def coverage(rows, grid):
    expected = planned_cells(grid)
    prefix = VARIANTS[grid][0] + "_"
    selected = [r for r in rows if r.get("dataset_variant", "").startswith(prefix)]
    grouped = defaultdict(list)
    for row in selected:
        grouped[identity(row)].append(row)
    terminal = {key for key, group in grouped.items() if any(r.get("status") in ("ok", "failed") for r in group)} & expected
    duplicate_configs = sum(len(group) > 1 for group in grouped.values())
    duplicate_keys = sum(n - 1 for n in Counter(r.get("run_key", "") for r in selected).values() if n > 1)
    unexpected = set(grouped) - expected
    complete = terminal == expected and not (duplicate_configs or duplicate_keys or unexpected)
    return {"grid": grid, "rows": len(selected), "expected": len(expected),
            "terminal_cells": len(terminal), "missing": len(expected - terminal),
            "statuses": dict(Counter(r.get("status", "") for r in selected)),
            "duplicate_configurations": duplicate_configs, "duplicate_run_keys": duplicate_keys,
            "unexpected_cells": len(unexpected), "complete": complete}


def eligible_corrected_c(row):
    return (row.get("status") == "ok"
            and row.get("dataset_variant") in {
                "audited_v2_diabetes_C_fully_group_safe", "audited_v2_heart_C_fully_group_safe",
                "audited_v2_heart_cleaned_C_fully_group_safe"}
            and row.get("split_protocol") == "fully_group_safe"
            and row.get("reducer_scope") == "train_only"
            and str(row.get("test_predictor_overlap_rows")) == "0")


def fixed_comparisons(rows):
    comparisons = []
    for track in ("diabetes", "heart"):
        for seed in (("42", "0", "1", "2") if track == "diabetes" else ("42",)):
            selected = {label: [r for r in rows if r.get("track") == track and str(r.get("seed")) == seed
                               and r.get("dataset_variant") == f"audited_v2_{track}_{variant}"
                               and (r.get("model"), r.get("sampler"), r.get("reducer")) == ("PaRSEL", "ROS", "LDA")]
                        for label, variant in (("A", "A_literal_reduce_first"), ("C", "C_fully_group_safe"))}
            row = {"track": track, "seed": seed, "status": "pending", "reason": "missing matched A/C cells"}
            if any(len(group) > 1 for group in selected.values()):
                row.update(status="ambiguous", reason="multiple rows for a fixed configuration")
            elif all(len(group) == 1 for group in selected.values()):
                a, c = selected["A"][0], selected["C"][0]
                if (a.get("status") != "ok" or not eligible_corrected_c(c)
                        or a.get("split_protocol") != "paper_random_reduce_first"
                        or a.get("reducer_scope") != "full_data_leaky"
                        or a.get("run_key") == c.get("run_key")):
                    row.update(status="unavailable", reason="failed row or inconsistent C provenance")
                else:
                    try:
                        values = [float(r[metric]) for r in (a, c) for metric in ("accuracy", "roc_auc")]
                        if not all(math.isfinite(value) and 0 <= value <= 1 for value in values):
                            raise ValueError("nonfinite metric")
                        differences = {f"{metric}_gap_A_minus_C": float(a[metric]) - float(c[metric]) for metric in ("accuracy", "roc_auc")}
                        row.update(status="ok", reason="fixed cell; diagnostic A is not a generalisation estimate",
                                   A_run_key=a["run_key"], C_run_key=c["run_key"], **differences)
                    except (KeyError, ValueError, TypeError):
                        row.update(status="unavailable", reason="missing or nonfinite metric")
            comparisons.append(row)
    return comparisons


def render(rows, components=()):
    lines = ["## Ledger evidence and protocol coverage", "",
             ("Coverage counts logical configurations, not raw rows or operating thresholds. "
             "The two protocol grids are separate. Duplicate configurations remain visible and prevent completion certification."), "",
             "| Grid | Raw rows | Terminal cells | Expected | Missing | Duplicate configurations | Duplicate keys | Unexpected cells | Terminal coverage complete |",
             "|---|---:|---:|---:|---:|---:|---:|---:|---|"]
    for grid in VARIANTS:
        stats = coverage(rows, grid)
        lines.append(f"| {grid} | {stats['rows']} | {stats['terminal_cells']} | {stats['expected']} | {stats['missing']} | "
                     f"{stats['duplicate_configurations']} | {stats['duplicate_run_keys']} | {stats['unexpected_cells']} | {'yes' if stats['complete'] else 'no'} |")
    known = sum(coverage(rows, grid)["rows"] for grid in VARIANTS)
    if known != len(rows):
        lines.extend(["", f"Unclassified protocol rows: {len(rows) - known}. Investigate before certifying completeness."])
    lines.extend(["", "### Prespecified PaRSEL + ROS + LDA comparisons", "",
                  ("**paper protocol - not a valid generalisation estimate** applies to A. "
                  "Gaps are A minus C on the same track and seed, never a comparison of test-selected maxima."), "",
                  "| Track | Seed | Status | Accuracy gap A−C | ROC-AUC gap A−C | Evidence |",
                  "|---|---:|---|---:|---:|---|"])
    for row in fixed_comparisons(rows):
        if row["status"] == "ok":
            lines.append(f"| {row['track']} | {row['seed']} | ok | {row['accuracy_gap_A_minus_C']:.6f} | "
                         f"{row['roc_auc_gap_A_minus_C']:.6f} | `{row['A_run_key']}` / `{row['C_run_key']}` |")
        else:
            lines.append(f"| {row['track']} | {row['seed']} | {row['status']} | — | — | {row['reason']} |")
    lines.extend(["", "### Component evaluation ledger", ""])
    if not components:
        lines.append("No component evaluation rows are recorded. Synthetic unit tests are not project performance results.")
    else:
        statuses = Counter(row.get("status", "") for row in components)
        lines.append(f"Recorded rows: {len(components)}. Status counts: {dict(sorted(statuses.items()))}.")
        duplicates = sum(n - 1 for n in Counter(row.get("run_key", "") for row in components).values() if n > 1)
        lines.append(f"Duplicate component run keys: {duplicates}. No component is selected by test performance.")
    return "\n".join(lines)


def render_from_ledgers():
    return render(read_rows(ROOT / "results" / "paper_protocol_replication.csv"),
                  read_rows(ROOT / "results" / "component_experiments.csv"))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    result = render_from_ledgers() + "\n"
    if args.output:
        args.output.write_text(result, encoding="utf-8")
    else:
        print(result, end="")


if __name__ == "__main__":
    main()
