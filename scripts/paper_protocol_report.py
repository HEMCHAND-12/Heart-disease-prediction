"""Render a traceable report section from paper-protocol and baseline CSVs."""

from __future__ import annotations

import argparse

import pandas as pd

from scripts.evidence_report import read_rows, render
from scripts.run_experiments import RESULTS

PAPER_RESULTS = RESULTS / "paper_protocol_replication.csv"
REPORT = RESULTS.parent / "docs" / "final_report.md"
START = "<!-- PAPER-PROTOCOL-REPLICATION:START -->"
END = "<!-- PAPER-PROTOCOL-REPLICATION:END -->"
CELL = ("PaRSEL", "ROS", "LDA")


def _metric(row: pd.Series, name: str) -> str:
    value = row.get(name)
    return "—" if pd.isna(value) else f"{float(value):.4f}"


def _confusion(row: pd.Series) -> str:
    if any(pd.isna(row.get(key)) for key in ("tn", "fp", "fn", "tp")):
        return "—"
    return "[" + ", ".join(f"{int(row[key]):,}" for key in ("tn", "fp", "fn", "tp")) + "]"


def _table_row(label: str, seed: str, overlap: str, row: pd.Series | None) -> str:
    if row is None:
        return f"| {label} | {seed} | {overlap} | unavailable | — | — | — | — | — | — | — |"
    if row.status != "ok":
        return (
            f"| {label} | {seed} | {overlap} | {row.status} | — | — | — | — | — | — | — |"
        )
    return "| " + " | ".join([
        label, seed, overlap, _metric(row, "accuracy"), _metric(row, "precision"),
        _metric(row, "recall"), _metric(row, "f1_binary"), _metric(row, "f1_weighted"),
        _metric(row, "roc_auc"), _confusion(row),
    ]) + " |"


def _paper_row(track: str) -> str:
    if track == "diabetes":
        cells = ["Noor et al. reported", "—", "—", "about 0.97", "above 0.90", "about 0.67–0.70", "about 0.80", "not reported", "about 0.98", "—"]
    else:
        cells = ["Noor et al. Table 12 ProWRAS + LDA", "—", "—", "0.98", "0.94", "0.97", "0.95", "not reported", "not reported", "—"]
    return "| " + " | ".join(cells) + " |"


def _baseline(track: str) -> pd.Series:
    if track == "diabetes":
        frame = pd.read_csv(RESULTS / "all_runs.csv")
        rows = frame[
            frame.run_key.eq("phase1:paper_faithful:ROS:LDA:PaRSEL:42") & frame.status.eq("ok")
        ]
    else:
        frame = pd.read_csv(RESULTS / "heart_experiments.csv")
        rows = frame[
            frame.run_key.eq("HEART:PAPER:PaRSEL:ROS:LDA:seed42:balanced_noop_v2") & frame.status.eq("ok")
        ]
    if rows.empty:
        raise ValueError(f"Missing leakage-free {track} PaRSEL + ROS + LDA baseline")
    return rows.iloc[-1]


def _paper_rows(frame: pd.DataFrame, track: str, variant: str) -> pd.DataFrame:
    return frame[
        frame.track.eq(track)
        & frame.dataset_variant.eq(f"paper_protocol_leaky_{track}_{variant}")
        & frame.sampler.eq(CELL[1])
        & frame.reducer.eq(CELL[2])
        & frame.model.eq(CELL[0])
    ].sort_values("seed")


def _distance(row: pd.Series, target_accuracy: float, target_f1: float) -> float:
    return abs(float(row.accuracy) - target_accuracy) + abs(float(row.f1_binary) - target_f1)


def _closest_statement(frame: pd.DataFrame, track: str, variants: list[str], target_acc: float, target_f1: float) -> str:
    distances: dict[str, float] = {}
    for variant in variants:
        rows = _paper_rows(frame, track, variant)
        rows = rows[rows.status.eq("ok")]
        if rows.empty:
            continue
        mean_row = pd.Series({"accuracy": rows.accuracy.astype(float).mean(), "f1_binary": rows.f1_binary.astype(float).mean()})
        distances[variant] = _distance(mean_row, target_acc, target_f1)
    if not distances:
        return "No successful selected-cell rows permit a direction-of-change comparison."
    closest = min(distances, key=distances.get)
    baseline = _baseline(track)
    baseline_distance = abs(float(baseline.accuracy) - target_acc) + abs(float(baseline.f1) - target_f1)
    direction = (
        "closer than the leakage-free result, so the measured departures move this fixed cell toward the rounded paper pair."
        if distances[closest] < baseline_distance
        else "not closer than the leakage-free result, so these measurements do not show movement toward the rounded paper pair."
    )
    return (
        f"For the prespecified PaRSEL + ROS + LDA cell, **{closest}** is closest to the paper's "
        f"accuracy/F1 pair by the mean absolute two-metric distance ({distances[closest]:.4f}); "
        f"the leakage-free distance is {baseline_distance:.4f}. This is descriptive: it is {direction} "
        "It does not select a model."
    )


def render_section() -> str:
    frame = pd.read_csv(PAPER_RESULTS)
    frame = frame[frame.dataset_variant.str.startswith("paper_protocol_leaky_")]
    if frame.run_key.duplicated().any():
        raise ValueError("Paper-protocol result ledger contains duplicate run keys")
    expected = 1152
    if len(frame) != expected:
        raise ValueError(f"Paper-protocol grid is incomplete: {len(frame)} of {expected} rows")

    pieces = [
        "## Paper-protocol replication",
        "",
        "This isolated experiment intentionally follows the paper's reducer-before-split ordering in variants B and C. Those rows **may be biased and are not valid generalisation estimates**; they never informed the final models, thresholds, or demo. Main-result leakage checks remain unchanged. Variant A is a plain stratified row split with train-fitted preprocessing/reduction. B fits preprocessing and the reducer on all rows before a predictor-grouped holdout, isolating the reducer-order departure. C combines full-data reduction with the plain random split. All samplers touch training rows only. The selected reporting cell is fixed in advance as PaRSEL + ROS + LDA; it is not picked by test performance. The full grid, including all standalones and weighted F1, is in `results/paper_protocol_replication.csv`.",
        "",
        "This historical protocol grid uses the documented LogitBoost-style surrogate and ROS/SMOTE/ADASYN. The separately implemented true LogitBoost and explicit sampler reimplementations do not retroactively change these rows. Current component availability and limitations are documented in `docs/component_implementations.md`.",
        "",
        "### Diabetes track",
        "",
        "The paper values below are approximate claims transcribed from the comparison already documented above. Leakage-free metrics come from the Phase 1 train-only reduction result. A/B/C use their respective row-level split seeds; predictor overlap counts are numbers of test rows whose predictor tuple occurs in training.",
        "",
        "**Table 24. Diabetes paper-protocol replication, fixed PaRSEL + ROS + LDA cell. Confusion order: TN, FP, FN, TP.**",
        "",
        "| Protocol | Seed | Test predictor overlap rows | Accuracy | Precision | Recall | Binary F1 | Weighted F1 | ROC-AUC | Confusion |",
        "|---|---:|---:|---:|---:|---:|---:|---:|---:|---|",
        _paper_row("diabetes"),
    ]
    baseline = _baseline("diabetes")
    pieces.append(_table_row("Leakage-free Phase 1 PaRSEL + ROS + LDA", "42", "not applicable", pd.Series({
        "status": "ok", "accuracy": baseline.accuracy, "precision": baseline.precision,
        "recall": baseline.recall, "f1_binary": baseline.f1, "f1_weighted": float("nan"),
        "roc_auc": baseline.roc_auc, "tn": baseline.tn, "fp": baseline.fp,
        "fn": baseline.fn, "tp": baseline.tp,
    })))
    for variant, label in (("paper_random_split", "A: random split"), ("paper_reduce_first", "B: reduce first"), ("paper_random_reduce_first", "C: both")):
        for row in _paper_rows(frame, "diabetes", variant).itertuples(index=False):
            pieces.append(_table_row(label, str(row.seed), str(int(row.test_predictor_overlap_rows)), pd.Series(row._asdict())))
    pieces.extend(["", _closest_statement(frame, "diabetes", ["paper_random_split", "paper_reduce_first", "paper_random_reduce_first"], .97, .80), ""])

    pieces.extend([
        "### Heart track",
        "",
        "The source has 70,000 rows, and ROS/SMOTE/ADASYN remain no-ops because its training classes are within the established 1% balance tolerance. The paper's 98/94/97/95 Table 12 cell used ProWRAS + LDA; ProWRAS was not evaluated in this historical protocol grid, so these are reducer/model protocol comparisons and not a configuration-matched reproduction. The project ProWRAS reimplementation belongs to separate component configurations. The cleaning sensitivity removes duplicate predictor/label rows (ignoring ID) and applies the documented plausibility limits before splitting.",
        "",
        "**Table 25. Heart paper-protocol replication, fixed PaRSEL + ROS + LDA cell. Confusion order: TN, FP, FN, TP.**",
        "",
        "| Protocol | Seed | Test predictor overlap rows | Accuracy | Precision | Recall | Binary F1 | Weighted F1 | ROC-AUC | Confusion |",
        "|---|---:|---:|---:|---:|---:|---:|---:|---:|---|",
        _paper_row("heart"),
    ])
    baseline = _baseline("heart")
    pieces.append(_table_row("Leakage-free heart PaRSEL + ROS + LDA", "42", "not applicable", pd.Series({
        "status": "ok", "accuracy": baseline.accuracy, "precision": baseline.precision,
        "recall": baseline.recall, "f1_binary": baseline.f1, "f1_weighted": float("nan"),
        "roc_auc": baseline.roc_auc, "tn": baseline.tn, "fp": baseline.fp,
        "fn": baseline.fn, "tp": baseline.tp,
    })))
    for variant, label in (("paper_random_split", "A: random split"), ("paper_reduce_first", "B: reduce first"), ("paper_random_reduce_first", "C: both"), ("paper_style_cleaning", "Cleaning + C")):
        for row in _paper_rows(frame, "heart", variant).itertuples(index=False):
            pieces.append(_table_row(label, str(row.seed), str(int(row.test_predictor_overlap_rows)), pd.Series(row._asdict())))
    clean_rows = _paper_rows(frame, "heart", "paper_style_cleaning")
    cleaned_count = int(clean_rows.cleaned_rows.iloc[0]) if not clean_rows.empty else 0
    pieces.append(f"The paper-style cleaning filter retained **{cleaned_count:,} rows** before splitting.")
    pieces.extend(["", _closest_statement(frame, "heart", ["paper_random_split", "paper_reduce_first", "paper_random_reduce_first", "paper_style_cleaning"], .98, .95), ""])
    pieces.extend([
        "The intended conclusion is limited to whether the measured, deliberately paper-style departures move this fixed cell toward the rounded paper targets. It does not validate the leaky procedure; overlap rows and the reduction scope make the difference explicit. The paper-protocol ledger records the remaining model/sampler/reducer cells, binary F1, weighted F1 for all standalone learners, ROC-AUC, and confusion counts.",
    ])
    return "\n".join(pieces)


def render_partial_section() -> str:
    frame = pd.read_csv(PAPER_RESULTS)
    if frame.run_key.duplicated().any():
        raise ValueError("Paper-protocol result ledger contains duplicate run keys")
    legacy = frame[frame.dataset_variant.str.startswith("paper_protocol_leaky_")]
    audited = frame[frame.dataset_variant.str.startswith("audited_v2_")]
    pieces = [
        "## Paper-protocol replication (incomplete)", "",
        ("**paper protocol - not a valid generalisation estimate**. Legacy A/B/C labels do not match the master task. "
        "Legacy A uses random row splits and train-only reduction; B uses group splits and full-data reduction; "
        "C uses random row splits and full-data reduction. Preserve these meanings and run keys."), "",
        (f"Legacy grid: **{len(legacy)}/1,152** recorded rows. Corrected audited_v2 grid: **{len(audited)}/1,152** recorded rows. "
        "These are separate grids; rows are not combined to claim completion."), "",
        ("Corrected A_literal_reduce_first uses full-data reduction and a random row split. "
        "B_random_train_only fits reduction on training rows but permits duplicate overlap across the outer random split. "
        "C_fully_group_safe uses grouped outer and OOF partitions, with preprocessing, reduction and sampling fitted inside OOF training folds. "
        "Only C is intended as the fully leakage-free protocol. All sampling is training-only. "
        "No-reduction A has no fitted reducer to leak. Scores remain uncalibrated."), "",
        "| Grid | Track | Protocol | Status | Recorded rows |", "|---|---|---|---|---:|",
    ]
    for grid_name, subset in (("legacy", legacy), ("audited_v2", audited)):
        for (track, variant, status), group in subset.groupby(["track", "dataset_variant", "status"]):
            pieces.append(f"| {grid_name} | {track} | {variant} | {status} | {len(group)} |")
    pieces += ["", render(frame.to_dict("records"), read_rows(RESULTS / "component_experiments.csv")), "",
               "See `docs/RUNBOOK.md` for resume commands. Incomplete grids remain verifier failures."]
    return "\n".join(pieces)


def update_report(allow_partial: bool = False) -> None:
    report = REPORT.read_text(encoding="utf-8")
    if START not in report or END not in report:
        raise ValueError("Report does not contain the paper-protocol section markers")
    start = report.index(START) + len(START)
    end = report.index(END)
    section = render_partial_section() if allow_partial else render_section()
    report = report[:start] + "\n\n" + section + "\n\n" + report[end:]
    REPORT.write_text(report, encoding="utf-8")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--allow-partial", action="store_true", help="Publish explicit incomplete coverage, never fabricate cells")
    update_report(parser.parse_args().allow_partial)
