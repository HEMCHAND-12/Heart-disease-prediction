"""Regenerate evidence-bound report sections, heart review and HTML slides."""
from __future__ import annotations

import html
import re
from collections import Counter

from scripts.evidence_report import read_rows
from scripts.evidence_report import render as render_evidence
from scripts.paper_comparison import markdown, recorded_sampling_skip, value_tuple, write_outputs

START = "<!-- GENERATED-PAPER-COMPARISON:START -->"
END = "<!-- GENERATED-PAPER-COMPARISON:END -->"
HEART_START = "<!-- GENERATED-HEART-INTERPRETATION:START -->"
HEART_END = "<!-- GENERATED-HEART-INTERPRETATION:END -->"


def replace_block(text, body):
    block = START + "\n" + body + "\n" + END
    if START in text and END in text:
        return text[:text.index(START)] + block + text[text.index(END) + len(END):]
    return text.rstrip() + "\n\n" + block + "\n"


def status_text(records):
    if not records:
        return "planned — not run"
    counts = Counter(row.get("status", "") for row in records)
    return "recorded evidence: " + ", ".join(f"{name}={count}" for name, count in sorted(counts.items()))


def current_status(root, summary):
    components = read_rows(root / "results" / "component_experiments.csv")
    e3 = [r for r in components if r.get("model") in ("LightGBM", "CatBoost") or any(n in r.get("bases", "") for n in ("LightGBM", "CatBoost"))]
    return {"E3 evaluation": status_text(e3), "J8 training CV checkpoints": status_text(read_rows(root / "results" / "tuning_cv.csv")), "J8 tuned evaluation": status_text(summary["tuning_results"]),
            "E8 shared-feature evaluation": status_text(summary["external_results"])}


def primary(summary, table):
    return [r for r in summary["rows"] if r["paper_table"] == table and r["variant"] in ("grouped_components", "grouped_true_meta", "training_CV_selected")]


def e3_table(summary):
    lines = ["| Track | Model / bases | Status | Accuracy | ROC-AUC | Run key |", "|---|---|---|---:|---:|---|"]
    for row in summary.get("e3_results", []):
        measured = row.get("status") == "ok"
        lines.append(f"| {row['track']} | {row['model']} / {row['bases']} | {row['status']} | {row.get('accuracy', 'not run') if measured else 'not run'} | {row.get('roc_auc', 'not run') if measured else 'not run'} | `{row['run_key']}` |")
    if len(lines) == 2:
        lines.append("| not run | No E3 terminal rows | missing | not run | not run | not run |")
    return "\n".join(lines)


def heart_interpretation(root):
    """Describe recorded sampling and target outcomes without choosing a model."""
    from scripts.final_status import maximum, metric_inventory
    records = [r for r in read_rows(root / "results" / "component_experiments.csv")
               if r.get("track") == "heart" and r.get("status") == "ok"
               and r.get("sampler") in ("ProWRAS_reimplementation", "LoRAS_reimplementation")]
    skipped = [row for row in records if recorded_sampling_skip(row)]
    lines = ["### Current observed heart result and sampling interpretation", ""]
    if skipped:
        counts = sorted({row["class_counts_before"] for row in skipped})
        lines += [(f"In {len(skipped)} recorded heart ProWRAS/LoRAS re-implementation rows, the near-balanced policy **skipped sampling**. "
                  f"Training class counts before and after are identical: {'; '.join(counts)}. "
                  "These rows follow the configured no-balancing path and provide **no evidence of a ProWRAS or LoRAS sampling benefit**. "
                  "The names identify requested re-implementations, not reference code; no synthetic observations were added in those final training fits."), ""]
        paired = 0
        for a in skipped:
            if a["sampler"] != "ProWRAS_reimplementation":
                continue
            for b in skipped:
                fields = ("model", "reducer", "meta", "bases", "seed")
                if b["sampler"] == "LoRAS_reimplementation" and all(a.get(k) == b.get(k) for k in fields):
                    metrics = ("accuracy", "precision", "recall", "f1_binary", "roc_auc", "tn", "fp", "fn", "tp")
                    if all(a.get(k) and a.get(k) == b.get(k) for k in metrics):
                        paired += 1
        if paired:
            lines += [(f"The {paired} matched ProWRAS/LoRAS model pairs have identical recorded metrics. "
                      "Prediction vectors were not saved in this component ledger, so equality of every individual prediction cannot be independently checked here."), ""]
    else:
        lines += ["No successful heart ProWRAS/LoRAS row with verified unchanged, near-balanced class counts is recorded; no sampling-skip claim can be verified.", ""]
    honest = [r for name, group in metric_inventory(root).items() if name.startswith("heart:") for r in group]
    top = maximum(honest, "accuracy")
    if top:
        accuracy = float(top["accuracy"])
        verdict = "No eligible saved heart result reached 95% or 98% accuracy." if accuracy < .95 else f"At least 95% reached: yes; at least 98% reached: {'yes' if accuracy >= .98 else 'no'}."
        lines += [(f"The largest eligible recorded heart accuracy is **{100 * accuracy:.4f}%**, with ROC-AUC {float(top['roc_auc']):.6f}, "
                  f"under `{top['run_key']}`. "
                  f"{verdict} "
                  "This is an observed result, not a theoretical ceiling or a forecast for unfinished experiments."), ""]
    else:
        lines += ["No eligible heart test result exists; the 95%/98% outcome is unverified.", ""]
    raw = next((r for r in read_rows(root / "results" / "heart_clean_v2.csv")
                if r.get("run_key") == "HEART:CLEAN:raw_raw:XGBoost:none:max_f1:clean_v2" and r.get("status") == "ok"), None)
    if raw:
        lines += [(f"Historical raw-heart XGBoost recorded ROC-AUC {float(raw['roc_auc']):.6f} under `{raw['run_key']}`. "
                  "Accuracy depends on the decision threshold; AUC measures ranking. These model/reducer comparisons do not isolate threshold effects or establish a causal sampling improvement."), ""]
    return "\n".join(lines).rstrip()


def heart_review(root, summary):
    from scripts.final_status import maximum, metric_inventory, metric_lines
    lines = ["# Heart target review — generated from ledgers", "",
             ("Regenerate with `python -m scripts.paper_comparison --refresh`. No test score is used to choose a model. "
             "Table 12's published values are claims, not optimisation targets. The source sizes, averaging conventions and implementations differ."), "",
             heart_interpretation(root), "",
             "## Observed honest results", "", *metric_lines(root), "",
             "## Current Table 12 comparisons", "", markdown(primary(summary, 12)), "",
             "## Historical heart rows (not newly certified)", "",
             "| Run key | Accuracy | ROC-AUC | Scope |", "|---|---:|---:|---|"]
    rows = read_rows(root / "results" / "heart_clean_v2.csv") + read_rows(root / "results" / "heart_experiments.csv")
    for row in rows:
        if row.get("status") != "ok" or not (row.get("threshold_name") == "max_f1" or row.get("record_type") == "final_test"):
            continue
        scope = row.get("dataset_version", "historical final model")
        if row.get("model") == "PaRSEL":
            scope += "; historical stack OOF limitations remain"
        lines.append(f"| `{row['run_key']}` | {row.get('accuracy', 'not run')} | {row.get('roc_auc', 'not run')} | {scope} |")
    lines += ["", "## New component and training-selected heart evaluations", "",
              "| Run key | Status | Model/sampler/reducer | Accuracy | ROC-AUC |", "|---|---|---|---:|---:|"]
    new_rows = [r for r in read_rows(root / "results" / "component_experiments.csv") + summary["tuning_results"] if r.get("track") == "heart"]
    if not new_rows:
        lines.append("| not run | missing | No new heart component or tuned result | not run | not run |")
    for row in new_rows:
        measured = row.get("status") == "ok"
        lines.append(f"| `{row['run_key']}` | {row.get('status', 'missing')} | {row.get('model')}/{row.get('sampler')}/{row.get('reducer')} | "
                     f"{row.get('accuracy', 'not run') if measured else 'not run'} | {row.get('roc_auc', 'not run') if measured else 'not run'} |")
    baseline = next((r for r in rows if r.get("run_key") == "HEART:CLEAN:clean_clean:XGBoost:none:max_f1:clean_v2"), None)
    lines += ["", "## Change from the earlier heart observation", "",
              "The earlier rounded 71.63% refers to the following exact ledger row. Percentage-point differences below are descriptive across the stated populations; they do not isolate a sampler's causal effect or select the next model.", ""]
    if baseline:
        lines.append(f"Baseline `{baseline['run_key']}`: accuracy {baseline['accuracy']}; AUC {baseline['roc_auc']}.")
        lines += ["", "| Configuration / meta / population | Run key | Accuracy | AUC | Accuracy difference from baseline (percentage points) |", "|---|---|---:|---:|---:|"]
        for row in new_rows:
            if row.get("status") == "ok":
                delta = 100 * (float(row["accuracy"]) - float(baseline["accuracy"]))
                lines.append(f"| {row.get('model')}/{row.get('sampler')}/{row.get('reducer')}/{row.get('meta', 'training-CV-selected')}; raw heart | `{row['run_key']}` | {row['accuracy']} | {row['roc_auc']} | {delta:+.6f} |")
    else:
        lines.append("The historical baseline row is absent; no numeric baseline gap can be verified.")
    for label, predicate in (("ProWRAS", lambda r: r.get("sampler") == "ProWRAS_reimplementation"),
                             ("LoRAS", lambda r: r.get("sampler") == "LoRAS_reimplementation"),
                             ("True LogitBoost", lambda r: r.get("meta") == "LogitBoost_true"),
                             ("Training CV tuning", lambda r: "selected_candidate" in r)):
        records = [r for r in new_rows if predicate(r)]
        lines.append(f"- {label}: {status_text(records)}. See exact configuration rows above; failed/missing rows establish no improvement.")
    honest = [r for name, records in metric_inventory(root).items() if name.startswith("heart:") for r in records]
    top = maximum(honest, "accuracy")
    if top:
        lines.append(f"\nAcross these eligible saved rows, >95% accuracy reached: **{'yes' if float(top['accuracy']) > .95 else 'no'}**; at least the paper's 98% reached: **{'yes' if float(top['accuracy']) >= .98 else 'no'}**. Observed maximum: {top['accuracy']} (`{top['run_key']}`). Historical stack OOF limitations are excluded from this verdict.")
    else:
        lines.append("\nNo eligible heart row exists; the target verdict is unverified.")
    lines += ["", "## Matched protocol gap", "", "A: **paper protocol - not a valid generalisation estimate**. These are fixed PaRSEL + ROS + LDA pairs.", ""]
    for pair in summary["protocol_comparisons"]:
        if pair["track"] == "heart":
            lines.append(str(pair))
    lines += ["", ("No theoretical performance ceiling is inferred from these rows. No >95% or paper-target claim is made for missing cells. "
              "Filtered and raw populations must not be compared as if training alone caused their score difference. "
              "See generated comparison files for matched A/C diagnostics; missing pairs remain pending.")]
    return "\n".join(lines) + "\n"


def html_table(records):
    headings = ("Model/reducer", "Variant", "Paper A/F/P/R", "Ours A/F/P/R", "Status", "Run key")
    body = ["<table><thead><tr>" + "".join(f"<th>{h}</th>" for h in headings) + "</tr></thead><tbody>"]
    for row in records:
        values = (f"{row['model']} / {row['reducer']}", row["variant"], row["paper_values"], row["our_values"], row["status"], row["run_key"] or "not run")
        body.append("<tr>" + "".join(f"<td>{html.escape(str(v))}</td>" for v in values) + "</tr>")
    return "".join(body) + "</tbody></table>"


def slides(root, summary, statuses):
    sections = [("<h1>PaRSEL: recorded evidence and limits</h1><p>Generated from source-hashed paper cells and immutable result ledgers. "
                "Code availability and successful evaluation are separate. This deck never fills missing cells with targets.</p>")]
    sections.append("<h2>Evaluation status</h2>" + "".join(f"<p>{html.escape(name)}: {html.escape(value)}</p>" for name, value in statuses.items()) +
                    "<p>ProWRAS/LoRAS: re-implementation, not reference code. Surrogate and true LogitBoost remain distinct.</p>")
    paragraphs = []
    for paragraph in heart_interpretation(root).split("\n\n")[1:]:
        rendered = re.sub(r"\*\*(.*?)\*\*", r"<strong>\1</strong>", html.escape(paragraph))
        rendered = re.sub(r"`(.*?)`", r"<code>\1</code>", rendered)
        paragraphs.append(f"<p>{rendered}</p>")
    sections.append("<h2>Observed heart results: sampling was checked</h2>" + "".join(paragraphs))
    if summary.get("e3_results"):
        rendered = "<table><thead><tr><th>Track / model / bases</th><th>Status</th><th>Accuracy / AUC</th><th>Run key</th></tr></thead><tbody>"
        for row in summary["e3_results"]:
            measured = row.get("status") == "ok"
            values = (f"{row['track']} / {row['model']} / {row['bases']}", row["status"],
                      f"{row.get('accuracy')} / {row.get('roc_auc')}" if measured else "not run", row["run_key"])
            rendered += "<tr>" + "".join(f"<td>{html.escape(value)}</td>" for value in values) + "</tr>"
        rendered += "</tbody></table>"
        sections.append("<h2>E3: recorded expanded base-learner results</h2>" + rendered + "<p>Only terminal ledger rows are displayed. Pending configurations remain not run; no test ranking selects a model.</p>")
    historical = summary.get("historical_final_results", [])
    if historical:
        content = "<h2>Frozen historical final-model rows</h2><p>These are the previously saved models, not new J8/J9 results or configuration-matched paper reproductions.</p>"
        for row in historical:
            content += f"<p>{html.escape(row['run_key'])}<br>Accuracy/F1/precision/recall: {html.escape(value_tuple(row))}</p>"
        sections.append(content)
    for table in range(3, 13):
        records = primary(summary, table)
        for start in range(0, len(records), 12):
            sections.append(f"<h2>Paper Table {table}: rows {start+1}–{min(start+12,len(records))}</h2>" +
                            html_table(records[start:start+12]) + "<p>Percentages: accuracy/F1/precision/recall. Similar configurations are not exact reproductions. "
                            f"Full provenance and historical/protocol variants: ../../docs/generated/paper_table_{table:02}.md</p>")
    protocol = "<h2>Fixed A-versus-C protocol comparisons</h2><p>paper protocol - not a valid generalisation estimate applies to A.</p>"
    for row in summary["protocol_comparisons"]:
        detail = f"accuracy gap A−C={row['accuracy_gap_A_minus_C']:.6f}" if row["status"] == "ok" else row["reason"]
        protocol += f"<p>{html.escape(row['track'])}, seed {row['seed']}: {html.escape(row['status'])}; {html.escape(detail)}</p>"
    sections.append(protocol)
    sections.append("<h2>External validation limits</h2><p>diabetes_shared_features_v1 uses only age, BMI and glucose. "
                    "It is not the final eight-feature model. Pima glucose is a different measurement; population and diagnosis differences remain. "
                    "No missing predictors are manufactured. Word export requires optional python-docx; see the runbook.</p>")
    style = "body{margin:0;background:#142330;color:#eef5fa;font:18px Arial}section{display:none;padding:28px;box-sizing:border-box;min-height:100vh}section.active{display:block}table{width:100%;border-collapse:collapse;font-size:14px;table-layout:fixed}td,th{padding:6px;border:1px solid #607585;overflow-wrap:anywhere;text-align:left}th{background:#25495d}h2{margin-top:0}p{line-height:1.4;overflow-wrap:anywhere}footer{margin-top:15px;font-size:14px}@media print{@page{size:A3 landscape;margin:10mm}body{background:white;color:#142330}section,section.active{display:block;min-height:0;break-after:page;padding:0}section:last-of-type{break-after:auto}th{background:#e3edf2}table{font-size:11px}td,th{padding:4px}}"
    count = len(sections)
    body = "".join(f'<section class="slide {"active" if i==0 else ""}">{content}<footer>{i+1}/{count} · Source: docs/generated/paper_comparison.json</footer></section>' for i, content in enumerate(sections))
    script = "const s=[...document.querySelectorAll('section')];let i=0;function go(n){i=Math.max(0,Math.min(s.length-1,n));s.forEach((e,j)=>e.classList.toggle('active',j===i))}document.addEventListener('keydown',e=>{if(['ArrowRight','PageDown',' '].includes(e.key)){e.preventDefault();go(i+1)}if(['ArrowLeft','PageUp'].includes(e.key)){e.preventDefault();go(i-1)}});"
    return f'<!doctype html><html><head><meta charset="utf-8"><title>PaRSEL ledger evidence</title><style>{style}</style></head><body>{body}<script>{script}</script></body></html>\n'


def refresh(root, summary=None):
    from scripts.final_status import metric_lines
    summary = summary or write_outputs(root)
    statuses = current_status(root, summary)
    block = ["## Generated paper Tables 3–12 and current evaluation status", "",
             ("Generated from `docs/generated/paper_comparison.json`; earlier report sections retain their frozen historical run scope. "
             "`ok` means a measured ledger row, not exact paper comparability or clinical validity. "
             "Missing cells read **not run**. Surrogate/true learners and reimplementations are explicit."), ""]
    block += [f"- {name}: {text}" for name, text in statuses.items()]
    block += ["", "### E3 recorded component evaluations", "", "Source: `generated/e3_components.csv`. These extensions add base learners to the fixed stack; they are separate from paper-table cells. No pending result is inferred.", "", e3_table(summary)]
    for table in range(3, 13):
        block += ["", f"### Published Table {table}: current component comparison", "", markdown(primary(summary, table)), "",
                  f"Historical and matched paper-protocol variants: [generated Table {table}](generated/paper_table_{table:02}.md)."]
    report = root / "docs" / "final_report.md"
    original = report.read_text()
    heart_block = HEART_START + "\n" + heart_interpretation(root) + "\n" + HEART_END
    if HEART_START in original and HEART_END in original:
        original = original[:original.index(HEART_START)] + heart_block + original[original.index(HEART_END) + len(HEART_END):]
    elif "## Executive Summary" in original:
        original = original.replace("## Executive Summary", "## Executive Summary\n\n" + heart_block, 1)
    else:
        original = original.rstrip() + "\n\n" + heart_block + "\n"
    protocol = render_evidence(read_rows(root / "results" / "paper_protocol_replication.csv"), read_rows(root / "results" / "component_experiments.csv"))
    (root / "docs" / "evidence_status.md").write_text(protocol + "\n")
    pstart, pend = "<!-- PAPER-PROTOCOL-REPLICATION:START -->", "<!-- PAPER-PROTOCOL-REPLICATION:END -->"
    if pstart in original and pend in original:
        left, right = original.index(pstart) + len(pstart), original.index(pend)
        original = original[:left] + "\n\n" + protocol + "\n\n" + original[right:]
    original = re.sub(r"Remaining planned work:.*?(?=\n\n|\Z)",
                      "Current evaluation status is generated below from ledger rows. E8 is a separate shared-feature model, not validation of the saved final diabetes model. No new evaluation is claimed without a row.", original)
    report.write_text(replace_block(original, "\n".join(block)))
    (root / "docs" / "heart_target_review.md").write_text(heart_review(root, summary))
    viva = root / "docs" / "viva_prep.md"
    if viva.exists():
        viva_text = viva.read_text().replace("The optional Word renderer also needs python-docx in the current environment.",
                                            "Word export availability is checked by the export command; installation alone is not an exported artifact.")
        viva_text = re.sub(r"22\. \*\*What remains unverified\?\*\*[^\n]*",
                           "22. **What remains unverified?** The generated ledger-bound answers below establish which full-size runs exist. Pima source authentication and measurement equivalence, original-author sampler equivalence, subject-level independence without patient identifiers, and clinical generalisation remain unverified. Export files are separately hashed in docs/export/manifest.json.", viva_text)
        details = ["## Current ledger-bound viva answers", "", *metric_lines(root), ""]
        details += [f"- {name}: {value}." for name, value in statuses.items()]
        details += ["", "For each protocol claim use these fixed pairs; A is paper protocol - not a valid generalisation estimate:", ""]
        details += [f"- {row}" for row in summary["protocol_comparisons"]]
        viva.write_text(replace_block(viva_text, "\n".join(details)))
    destination = root / "presentation_pack" / "slides"
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "presentation.html").write_text(slides(root, summary, statuses))
    copy = root / "presentation_pack" / "report" / "final_report.md"
    copy.parent.mkdir(parents=True, exist_ok=True)
    copy.write_text(report.read_text())
    return summary
