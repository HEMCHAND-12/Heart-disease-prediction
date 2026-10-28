"""Recompute report figures from saved result CSVs and compare with the report."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import t
from sklearn.metrics import (
    accuracy_score,
    average_precision_score,
    balanced_accuracy_score,
    brier_score_loss,
    confusion_matrix,
    f1_score,
    precision_score,
    recall_score,
    roc_auc_score,
)

from scripts.paper_protocol_report import render_section
from scripts.proposed_model import _delong_pvalue, _mcnemar_pvalue
from scripts.run_experiments import RESULTS, TARGET

ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "docs" / "final_report.md"


def _metric_values(y: np.ndarray, score: np.ndarray, threshold: float) -> dict[str, float | int]:
    prediction = (score >= threshold).astype(int)
    tn, fp, fn, tp = confusion_matrix(y, prediction, labels=[0, 1]).ravel()
    return {
        "accuracy": accuracy_score(y, prediction),
        "precision": precision_score(y, prediction, zero_division=0),
        "recall": recall_score(y, prediction, zero_division=0),
        "f1": f1_score(y, prediction, zero_division=0),
        "specificity": tn / (tn + fp),
        "balanced_accuracy": balanced_accuracy_score(y, prediction),
        "roc_auc": roc_auc_score(y, score),
        "pr_auc": average_precision_score(y, score),
        "brier_score": brier_score_loss(y, score),
        "tn": int(tn),
        "fp": int(fp),
        "fn": int(fn),
        "tp": int(tp),
    }


def _metric_cells(values: dict[str, float | int]) -> str:
    return " | ".join(
        [
            f"{values['accuracy']:.4f}",
            f"{values['precision']:.4f}",
            f"{values['recall']:.4f}",
            f"{values['f1']:.4f}",
            f"{values['specificity']:.4f}",
            f"{values['balanced_accuracy']:.4f}",
            f"{values['roc_auc']:.4f}",
            f"{values['pr_auc']:.4f}",
            f"{values['brier_score']:.4f}",
            f"[{values['tn']}, {values['fp']}, {values['fn']}, {values['tp']}]",
        ]
    )


def _ci(values: np.ndarray) -> tuple[float, float, float]:
    mean = float(np.mean(values))
    if len(values) <= 1:
        return mean, mean, mean
    half = float(t.ppf(0.975, len(values) - 1) * np.std(values, ddof=1) / np.sqrt(len(values)))
    return mean, mean - half, mean + half


def _ptext(value: float) -> str:
    return f"{value:.2e}".replace("e-0", "e-").replace("e+0", "e+") if value < 0.001 else f"{value:.3g}"


def verify() -> list[str]:
    report = REPORT.read_text(encoding="utf-8")
    mismatches: list[str] = []
    checks = 0

    def require(text: str, label: str) -> None:
        nonlocal checks
        checks += 1
        if text not in report:
            mismatches.append(f"{label}: expected report text {text!r}")

    def require_audit(text: str, label: str) -> None:
        nonlocal checks
        checks += 1
        if text not in audit:
            mismatches.append(f"{label}: expected audit text {text!r}")

    def require_pvalue(value: float, label: str) -> None:
        options = {
            f"{value:.2e}".replace("e-0", "e-").replace("e+0", "e+"),
            f"{value:.3g}",
            f"{value:.3f}",
            f"{value:.5f}",
        }
        if not any(option in report for option in options):
            mismatches.append(f"{label}: no report value matches p={value:.8g}")

    phase1 = pd.read_csv(RESULTS / "all_runs.csv")
    ext = pd.read_csv(RESULTS / "extension_results.csv")
    cardio_source = ROOT / "data" / "cardio_train.csv"
    cardio = pd.read_csv(cardio_source, sep=";")
    source_hash = hashlib.sha256(cardio_source.read_bytes()).hexdigest()
    audit = (ROOT / "docs" / "heart_data_audit.md").read_text(encoding="utf-8")
    require_audit(f"Tracked source: {len(cardio):,} rows; SHA-256 `{source_hash}`", "Heart tracked-source identity")
    require_audit(f"Loose project-root copy `cardio_train.csv`: {len(cardio):,} rows; SHA-256 `{source_hash}`", "Heart loose-copy identity")
    require_audit(f"Tracked-source schema: {len(cardio.columns)} columns", "Heart audit column count")
    require_audit("no exact duplicate full rows", "Heart duplicate count")
    require_audit("no null cells", "Heart null count")
    counts = cardio["cardio"].value_counts().sort_index()
    require_audit(
        f"{int(counts.loc[0]):,} negative (`cardio=0`) and {int(counts.loc[1]):,} positive (`cardio=1`)",
        "Heart class balance",
    )
    require_audit("20,000 rows larger", "Heart versus Table 12 row difference")
    require_audit("11 predictors", "Heart feature count")
    plausibility_counts = {
        "height below 100 cm": int(cardio.height.lt(100).sum()),
        "above 250 cm": int(cardio.height.gt(250).sum()),
        "weight below 20 kg": int(cardio.weight.lt(20).sum()),
        "above 300 kg": int(cardio.weight.gt(300).sum()),
        "systolic below 60": int(cardio.ap_hi.lt(60).sum()),
        "above 250": int(cardio.ap_hi.gt(250).sum()),
        "diastolic below 30": int(cardio.ap_lo.lt(30).sum()),
        "above 150": int(cardio.ap_lo.gt(150).sum()),
        "systolic below diastolic": int(cardio.ap_hi.lt(cardio.ap_lo).sum()),
    }
    for label, count in plausibility_counts.items():
        require_audit(f"{label} {count:,}", f"Heart plausibility count: {label}")
    bp_flags = pd.concat(
        [cardio.ap_hi.lt(60), cardio.ap_hi.gt(250), cardio.ap_lo.lt(30),
         cardio.ap_lo.gt(150), cardio.ap_hi.lt(cardio.ap_lo)],
        axis=1,
    )
    all_flags = pd.concat(
        [bp_flags, cardio.height.lt(100), cardio.height.gt(250),
         cardio.weight.lt(20), cardio.weight.gt(300)],
        axis=1,
    )
    require_audit(f"{int(bp_flags.any(axis=1).sum()):,} distinct rows meet at least one BP rule", "Heart distinct BP flags")
    require_audit(f"{int(all_flags.any(axis=1).sum()):,} distinct rows meet at least one of all listed", "Heart distinct total flags")
    if "The files are byte-identical." not in audit:
        mismatches.append("Heart audit does not record that loose and tracked files are identical")
    baseline = phase1.loc[
        phase1.run_key.eq("phase1:paper_faithful:ROS:none:PaRSEL:42")
    ].iloc[-1]

    # Phase 1 baseline and primary failed-row cause counts.
    b = {name: float(baseline[name]) for name in ("accuracy", "precision", "recall", "f1", "roc_auc", "pr_auc")}
    final_max = ext.loc[
        ext.run_key.eq("FINAL:test:max_f1:SMOTE:LogitBoost_style")
    ].iloc[-1]
    headline = {
        "Accuracy": ("about 97%", b["accuracy"], float(final_max.accuracy), "Not reproduced exactly; configurations differ"),
        "F1": ("about 80%", b["f1"], float(final_max.f1), "Partial numerical agreement; configurations differ"),
        "Precision": ("above 90% (often about 99%)", b["precision"], float(final_max.precision), "Partial numerical agreement; configurations differ"),
        "Recall": ("about 67–70%", b["recall"], float(final_max.recall), "Partial numerical agreement; configurations differ"),
        "ROC-AUC": ("about 98%", b["roc_auc"], float(final_max.roc_auc), "Not reproduced exactly; configurations differ"),
        "PR-AUC": ("Not clearly reported", b["pr_auc"], float(final_max.pr_auc), "Not comparable"),
    }
    for metric_name, (paper_value, baseline_value, final_value, verdict) in headline.items():
        require(
            f"| {metric_name} | {paper_value} | {baseline_value * 100:.2f}% | {final_value * 100:.2f}% | {verdict} |",
            f"Headline {metric_name}",
        )
    failed = phase1[phase1.status.eq("failed")]
    rfe_bug = int(failed.error.fillna("").str.contains(r"shape=\(0, 6\)").sum())
    interrupted = int(failed.error.fillna("").str.contains("Interrupted after >10 minutes").sum())
    unavailable = int(failed.error.fillna("").str.contains("smote-variants missing").sum())
    require(f"| RFE empty-validation bug (`shape=(0, 6)`) | {rfe_bug} |", "RFE failed count")
    require(f"| Interrupted Factor Analysis PaRSEL stack | {interrupted} |", "FA interrupted count")
    require(f"| Specialized sampler unavailable (`smote-variants` import failure) | {unavailable} |", "Unavailable sampler count")
    v3 = phase1[phase1.run_key.fillna("").str.contains("rfe_fixedn_v3")]
    v3_ok = v3[v3.status.eq("ok")]
    require(f"{len(v3)} RFE v3 rows have unique keys", "RFE v3 rerun count")
    require(f"{int(v3_ok.rfe_features.nunique())} predictors", "RFE selected count")

    lda = phase1.loc[
        phase1.run_key.eq("phase1:paper_faithful:ROS:LDA:PaRSEL:42")
    ].iloc[-1]
    lda_line = (
        f"| ROS + LDA | 97% / about 99% / about 67-70% / about 80% | "
        f"{lda.accuracy * 100:.2f}% / {lda.precision * 100:.2f}% / "
        f"{lda.recall * 100:.2f}% / {lda.f1 * 100:.2f}% |"
    )
    require(lda_line, "Phase 1 LDA metrics")
    fa = pd.read_csv(RESULTS / "phase1_fa_predictions.csv")
    fa_sgd = fa[fa.run_key.eq("phase1:paper_faithful:ROS:FA2:SGD:42:standalone_hardtimeout_v1")]
    fa_accuracy = float((fa_sgd.target.to_numpy() == fa_sgd.prediction.to_numpy()).mean())
    require(f"SGD accuracy with two FA components is {fa_accuracy * 100:.2f}%", "FA SGD 2-component accuracy")

    # E1 seed-level summary and paired tests.
    e1 = ext[(ext.extension == "E1") & (ext.record_type == "cv_summary")]
    reported_e1_metrics = {"accuracy", "precision", "recall", "f1", "roc_auc", "pr_auc"}
    for row in e1[e1.metric_name.isin(reported_e1_metrics)].itertuples():
        require(
            f"{row.mean:.4f} +/- {row.std:.4f} [{row.ci_low:.4f}, {row.ci_high:.4f}]",
            f"E1 {row.model} {row.metric_name} CV summary",
        )
    paired_rows = ext[(ext.extension == "E1") & (ext.record_type == "paired_test")]
    for row in paired_rows.itertuples():
        model = row.model
        require_pvalue(row.mcnemar_p, f"E1 McNemar p-value for {model}")
        require_pvalue(row.delong_p, f"E1 DeLong p-value for {model}")

    # E4/E5 three-seed means and t intervals, recomputed from saved seed summaries.
    e45 = ext[
        ext.extension.isin(["E4", "E5"])
        & ext.record_type.eq("cv_summary")
        & ext.metric_name.notna()
        & ext["mean"].notna()
    ]
    for row in e45.itertuples():
        require(
            f"{row.mean:.4f} +/- {row.std:.4f} [{row.ci_low:.4f}, {row.ci_high:.4f}]",
            f"{row.extension} {row.model_variant} {row.model} {row.metric_name} CV summary",
        )
    for extension in ("E4", "E5"):
        paired = ext[(ext.extension == extension) & (ext.record_type == "paired_test")]
        for row in paired.itertuples():
            require_pvalue(row.mcnemar_p, f"{extension} McNemar p-value {row.run_key}")
            require_pvalue(row.delong_p, f"{extension} DeLong p-value {row.run_key}")

    # E2 operating thresholds and E6 Brier evidence.
    operating_labels = {
        "default_0.50": "Default baseline",
        "max_f1": "Validation max-F1",
        "recall_at_least_0.90": "Validation recall >= 0.90",
    }
    for key in ("E2:threshold:default_0.50:PaRSEL", "E2:threshold:max_f1:PaRSEL", "E2:threshold:recall_at_least_0.90:PaRSEL"):
        row = ext[ext.run_key.eq(key)].iloc[-1]
        label = operating_labels[row.model_variant]
        line = (
            f"| {label} | {row.threshold:.6f} | {row.precision * 100:.2f}% | "
            f"{row.recall * 100:.2f}% | {row.f1 * 100:.2f}% |"
        )
        require(line, f"E2 operating point {key}")
    e2_scores = pd.read_csv(RESULTS / "e2_test_scores.csv")
    raw_brier = brier_score_loss(e2_scores.target.to_numpy(), e2_scores.score.to_numpy())
    require(f"| E2 uncalibrated | {raw_brier:.5f} |", "E6 raw Brier")
    for method in ("platt", "isotonic"):
        frame = pd.read_csv(RESULTS / f"e6_{method}_thresholds.csv")
        brier = float(frame.brier_score.iloc[0])
        require(f"| {method.title()} | {brier:.5f} |", f"E6 {method} Brier")

    # Final model test metrics: independently recomputed from the saved test prediction CSV.
    final_predictions = pd.read_csv(RESULTS / "final_model_test_predictions.csv")
    y = final_predictions[TARGET].to_numpy(dtype=int)
    scores = final_predictions.risk_probability.to_numpy(dtype=float)
    final_rows = ext[ext.extension.eq("FINAL") & ext.record_type.eq("test_evaluation")]
    for row in final_rows.itertuples():
        values = _metric_values(y, scores, float(row.threshold))
        label = "Final max-F1 (default)" if "max_f1" in row.run_key else "Final validation recall >= 0.90"
        counts = f"[{values['tn']:,}, {values['fp']:,}, {values['fn']:,}, {values['tp']:,}]"
        report_row = (
            f"| {label} | {row.threshold:.6f} | {values['accuracy']:.6f} | "
            f"{values['precision']:.6f} | {values['recall']:.6f} | {values['f1']:.6f} | "
            f"{values['specificity']:.6f} | {values['balanced_accuracy']:.6f} | "
            f"{values['roc_auc']:.6f} | {values['pr_auc']:.6f} | "
            f"{values['brier_score']:.6f} | {counts} |"
        )
        require(report_row, f"Final test metrics at {row.run_key}")
        for metric in ("accuracy", "precision", "recall", "f1", "specificity", "balanced_accuracy", "roc_auc", "pr_auc", "brier_score"):
            if not np.isclose(values[metric], getattr(row, metric), atol=1e-12):
                mismatches.append(f"{row.run_key}: CSV {metric} differs from recomputation")

    # Baseline default and max-F1 comparisons, including p-values from saved scores.
    baseline_rows = ext[ext.run_key.isin(["E2:threshold:default_0.50:PaRSEL", "E2:threshold:max_f1:PaRSEL"])]
    e2_scores = pd.read_csv(RESULTS / "e2_test_scores.csv")
    base_y = e2_scores.target.to_numpy(dtype=int)
    base_scores = e2_scores.score.to_numpy(dtype=float)
    final_default = final_rows[final_rows.run_key.str.contains(":max_f1:")].iloc[-1]
    final_prediction = (scores >= float(final_default.threshold)).astype(int)
    for row in baseline_rows.itertuples():
        predicted = (base_scores >= float(row.threshold)).astype(int)
        values = _metric_values(base_y, base_scores, float(row.threshold))
        comparison = (
            "Phase 1 baseline default" if row.model_variant == "default_0.50"
            else "Phase 1 baseline own max-F1"
        )
        mcnemar = _mcnemar_pvalue(y, predicted, final_prediction)
        delong = _delong_pvalue(y, base_scores, scores)
        line = (
            f"| {comparison} | {row.threshold:.6f} | {values['precision']:.6f} | "
            f"{values['recall']:.6f} | {values['f1']:.6f} | {mcnemar:.2e} | {delong:.2e} |"
        )
        require(line, f"Baseline threshold comparison {comparison}")

    # Paired PaRSEL-vs-surrogate RFE tests.
    rfe = pd.read_csv(RESULTS / "phase1_rfe_paired_tests.csv")
    for row in rfe[rfe.sampler.isin(["SMOTE", "ADASYN"])].itertuples():
        require_pvalue(row.mcnemar_p, f"PaRSEL vs surrogate McNemar RFE {row.sampler}")
        require_pvalue(row.delong_p, f"PaRSEL vs surrogate DeLong RFE {row.sampler}")

    # E7 subgroup metrics and sample size are checked directly from their CSVs.
    subgroup = pd.read_csv(RESULTS / "e7_subgroup_metrics.csv")
    for row in subgroup.itertuples():
        threshold_label = "max-F1" if row.threshold_name == "max_f1" else "screening"
        group_label = {
            "under_40": "under 40",
            "40_to_59": "age 40–59",
            "60_plus": "age 60+",
        }.get(row.group, row.group.title())
        counts = f"{row.n:,} / {row.positive_n:,} / {row.negative_n:,}"
        line = (
            f"| {threshold_label} | {group_label} | {counts} | {row.precision:.4f} | {row.recall:.4f} | "
            f"{row.f1:.4f} | {row.false_positive_rate:.4f} |"
        )
        require(line, f"E7 subgroup row {row.threshold_name}/{row.dimension}/{row.group}")
    shap_sample = pd.read_csv(RESULTS / "e7_shap_test_sample.csv")
    require(f"{len(shap_sample)} deterministic held-out test rows", "E7 sample size")
    e7_key = ext[ext.run_key.eq("E7:SHAP:500:final_model")]
    if len(e7_key) != 1 or e7_key.iloc[0].status != "ok":
        mismatches.append("E7 run key missing, repeated, or unsuccessful")

    # Heart results, single final test evaluation, and model/source provenance.
    heart_results_path = RESULTS / "heart_experiments.csv"
    heart_results = pd.read_csv(heart_results_path)
    if heart_results.run_key.duplicated().any():
        mismatches.append("Heart result CSV contains duplicate run keys")
    paper_noop = heart_results[
        heart_results.run_key.fillna("").str.contains("balanced_noop_v2")
        & heart_results.record_type.eq("paper_style")
    ]
    require(
        f"model/sampler/reducer grid has {len(paper_noop)} corrected paper-style rows",
        "Heart corrected grid count",
    )
    unavailable_prowras = heart_results[
        heart_results.sampler.eq("ProWRAS") & heart_results.status.eq("unavailable")
    ]
    require(
        f"{len(unavailable_prowras)} ProWRAS model/reducer cells are recorded unavailable",
        "Heart ProWRAS unavailable count",
    )
    model_labels = {
        "LogitBoost_surrogate": "LogitBoost-style surrogate",
        "PaRSEL": "PaRSEL stack",
    }
    paper_summary = paper_noop[paper_noop.sampler.eq("ROS")]
    for row in paper_summary.itertuples():
        label = model_labels.get(row.model, row.model)
        confusion = f"[{row.tn:,.0f}, {row.fp:,.0f}, {row.fn:,.0f}, {row.tp:,.0f}]"
        line = (
            f"| {label} | {row.accuracy:.4f} | {row.precision:.4f} | {row.recall:.4f} | "
            f"{row.f1:.4f} | {row.specificity:.4f} | {row.balanced_accuracy:.4f} | "
            f"{row.roc_auc:.4f} | {row.pr_auc:.4f} | {row.brier_score:.4f} | {confusion} |"
        )
        require(line, f"Heart paper-style table {row.model}/{row.reducer}")
    heart_cv = heart_results[heart_results.record_type.eq("final_cv")]
    require(
        f"Final model selection compared {len(heart_cv)} train-only CV candidates",
        "Heart final CV candidate count",
    )
    successful_heart_cv = heart_cv[heart_cv.status.eq("ok")]
    if len(heart_cv) != 18:
        mismatches.append(f"Heart final CV contains {len(heart_cv)} candidates, expected 18")
    if successful_heart_cv.empty:
        mismatches.append("Heart final CV has no successful candidates")
    heart_attempts = heart_results[heart_results.record_type.eq("final_test_attempt")]
    heart_test_rows = heart_results[heart_results.record_type.eq("final_test")]
    if len(heart_attempts) != 1 or len(heart_test_rows) != 2:
        mismatches.append("Heart final test must have one attempt marker and two threshold result rows")
    heart_predictions = pd.read_csv(RESULTS / "heart_model_test_predictions.csv")
    if len(heart_predictions) != 14_000:
        mismatches.append(f"Heart final test prediction rows={len(heart_predictions)}, expected 14000")
    heart_card = json.loads((ROOT / "models" / "heart_model_card.json").read_text(encoding="utf-8"))
    if heart_card.get("source_sha256") != source_hash:
        mismatches.append("Heart model-card source hash does not match the tracked source")
    if heart_card.get("source_last_changed_commit") != "3e1631ce968eac591aa14b9018066d837c0fc062":
        mismatches.append("Heart model-card source commit does not match git history")
    heart_fit_failures = heart_results[
        heart_results.record_type.eq("final_fit_attempt") & heart_results.status.eq("failed")
    ]
    failed_pairs = set(zip(heart_fit_failures.model, heart_fit_failures.reducer))
    eligible_heart_cv = successful_heart_cv[
        ~successful_heart_cv.apply(lambda row: (row.model, row.reducer) in failed_pairs, axis=1)
    ]
    if not eligible_heart_cv.empty:
        winner = eligible_heart_cv.loc[eligible_heart_cv.f1.astype(float).idxmax()]
        if (heart_card.get("model"), heart_card.get("reducer")) != (winner.model, winner.reducer):
            mismatches.append("Heart model card selection differs from the top-ranked CV candidate with a successful bounded fit")
        require(
            f"Selected heart configuration: {winner.model} + {winner.reducer}; mean CV F1 {float(winner.f1):.4f}",
            "Heart CV winner",
        )
        require(
            f"| {winner.model} | {winner.reducer} | {float(winner.f1):.4f} |",
            "Heart CV selection table row",
        )
        cv_sd = float(winner.model_variant.split("_sd_")[-1])
        require(
            f"| {winner.model} | {winner.reducer} | {float(winner.f1):.4f} | {cv_sd:.4f} |",
            "Heart CV table row",
        )
    for row in heart_test_rows.itertuples():
        point = row.run_key.split(":")[2]
        values = _metric_values(
            heart_predictions["cardio"].to_numpy(dtype=int),
            heart_predictions.risk_probability.to_numpy(dtype=float),
            float(row.threshold),
        )
        if any(not np.isclose(values[name], getattr(row, name), atol=1e-12) for name in (
            "accuracy", "precision", "recall", "f1", "specificity", "balanced_accuracy",
            "roc_auc", "pr_auc", "brier_score",
        )):
            mismatches.append(f"{row.run_key}: heart metric CSV differs from saved test predictions")
        if not np.isclose(values["f1"], row.f1, atol=1e-12):
            mismatches.append(f"{row.run_key}: heart F1 recomputation mismatch")
        point_label = (
            "Final max-F1 (default)" if point == "max_f1"
            else "Final validation recall >= 0.90"
        )
        confusion = f"[{values['tn']:,}, {values['fp']:,}, {values['fn']:,}, {values['tp']:,}]"
        line = (
            f"| {point_label} | {row.threshold:.6f} | {values['accuracy']:.6f} | "
            f"{values['precision']:.6f} | {values['recall']:.6f} | {values['f1']:.6f} | "
            f"{values['specificity']:.6f} | {values['balanced_accuracy']:.6f} | "
            f"{values['roc_auc']:.6f} | {values['pr_auc']:.6f} | "
            f"{values['brier_score']:.6f} | {confusion} |"
        )
        require(line, f"Heart final report row {row.run_key}")

    # clean_v1 has a separate append-only ledger and a group-safe split. These
    # report cells are checked against the earliest completed deterministic row.
    clean_path = RESULTS / "heart_clean_v1.csv"
    clean_rules_path = RESULTS / "cleaning_rules_v1.json"
    clean_split_path = ROOT / "splits" / "heart_clean_v1_group_split.csv"
    if not (clean_path.exists() and clean_rules_path.exists() and clean_split_path.exists()):
        mismatches.append("clean_v1 artefacts are incomplete")
    else:
        clean = pd.read_csv(clean_path)
        clean_hash = hashlib.sha256(clean_rules_path.read_bytes()).hexdigest()
        require(f"SHA-256 is `{clean_hash}`", "clean_v1 rules hash")
        duplicate_clean_keys = int(clean.run_key.duplicated().sum())
        if duplicate_clean_keys:
            mismatches.append(f"clean_v1 ledger has {duplicate_clean_keys} duplicate run-key rows")
        split = pd.read_csv(clean_split_path)
        clean_features = [
            "age", "gender", "height", "weight", "ap_hi", "ap_lo", "cholesterol",
            "gluc", "smoke", "alco", "active",
        ]
        raw_train = cardio.iloc[split.partition.eq("train").to_numpy()]
        raw_test = cardio.iloc[split.partition.eq("test").to_numpy()]
        overlap = set(map(tuple, raw_train[clean_features].itertuples(index=False, name=None))) & set(
            map(tuple, raw_test[clean_features].itertuples(index=False, name=None))
        )
        if overlap:
            mismatches.append(f"clean_v1 group split has {len(overlap)} shared predictor combinations")
        require("zero shared predictor\ncombinations", "clean_v1 group-safe split statement")
        clean_rows = clean[
            clean.record_type.eq("test_evaluation") & clean.status.eq("ok")
        ].sort_values("timestamp_utc")
        canonical = clean_rows.drop_duplicates(
            ["dataset_version", "model", "reducer", "threshold_name"], keep="first"
        )
        for row in canonical.itertuples():
            cell = " / ".join(
                f"{float(getattr(row, metric)):.4f}"
                for metric in ("accuracy", "precision", "recall", "f1", "specificity", "roc_auc", "pr_auc", "brier_score")
            )
            require(cell, f"clean_v1 metrics {row.run_key}")

    # The intentionally leaky paper-protocol section is regenerated from its
    # separate append-only ledger and exact baseline rows; the main result files
    # and final model artifacts are not consulted for selection.
    paper_path = RESULTS / "paper_protocol_replication.csv"
    if paper_path.exists():
        try:
            generated = render_section()
            if generated not in report:
                mismatches.append("Paper-protocol report section differs from the result-ledger rendering")
            paper = pd.read_csv(paper_path)
            if paper.run_key.duplicated().any():
                mismatches.append("Paper-protocol result CSV contains duplicate run keys")
            if len(paper) != 1152:
                mismatches.append(f"Paper-protocol result rows={len(paper)}, expected 1152")
        except (ValueError, KeyError, FileNotFoundError) as error:
            mismatches.append(f"Paper-protocol report verification could not complete: {error}")
    else:
        mismatches.append("Paper-protocol result CSV is missing")

    print(f"Recomputed and checked {checks} report values from results/*.csv.")
    if mismatches:
        print("MISMATCHES:")
        for mismatch in mismatches:
            print(f"- {mismatch}")
    else:
        print("Mismatches: none.")
    return mismatches


if __name__ == "__main__":
    raise SystemExit(bool(verify()))
