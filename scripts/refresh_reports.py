"""Regenerate evidence-bound report sections, heart review and HTML slides."""
from __future__ import annotations

import html
import re
from collections import Counter

from scripts.evidence_report import read_rows
from scripts.evidence_report import render as render_evidence
from scripts.paper_comparison import markdown, value_tuple, write_outputs

START = "<!-- GENERATED-PAPER-COMPARISON:START -->"
END = "<!-- GENERATED-PAPER-COMPARISON:END -->"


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


def heart_review(root, summary):
    lines = ["# Heart target review — generated from ledgers", "",
             ("Regenerate with `python -m scripts.paper_comparison --refresh`. No test score is used to choose a model. "
             "Table 12's published values are claims, not optimisation targets. The source sizes, averaging conventions and implementations differ."), "",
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
    style = "body{margin:0;background:#142330;color:#eef5fa;font:18px Arial}section{display:none;padding:28px;box-sizing:border-box;min-height:100vh}section.active{display:block}table{width:100%;border-collapse:collapse;font-size:14px;table-layout:fixed}td,th{padding:6px;border:1px solid #607585;overflow-wrap:anywhere;text-align:left}th{background:#25495d}h2{margin-top:0}p{line-height:1.4}footer{margin-top:15px;font-size:14px}"
    count = len(sections)
    body = "".join(f'<section class="slide {"active" if i==0 else ""}">{content}<footer>{i+1}/{count} · Source: docs/generated/paper_comparison.json</footer></section>' for i, content in enumerate(sections))
    script = "const s=[...document.querySelectorAll('section')];let i=0;function go(n){i=Math.max(0,Math.min(s.length-1,n));s.forEach((e,j)=>e.classList.toggle('active',j===i))}document.addEventListener('keydown',e=>{if(['ArrowRight','PageDown',' '].includes(e.key)){e.preventDefault();go(i+1)}if(['ArrowLeft','PageUp'].includes(e.key)){e.preventDefault();go(i-1)}});"
    return f'<!doctype html><html><head><meta charset="utf-8"><title>PaRSEL ledger evidence</title><style>{style}</style></head><body>{body}<script>{script}</script></body></html>\n'


def refresh(root, summary=None):
    summary = summary or write_outputs(root)
    statuses = current_status(root, summary)
    block = ["## Generated paper Tables 3–12 and current evaluation status", "",
             ("Generated from `docs/generated/paper_comparison.json`; earlier report sections retain their frozen historical run scope. "
             "`ok` means a measured ledger row, not exact paper comparability or clinical validity. "
             "Missing cells read **not run**. Surrogate/true learners and reimplementations are explicit."), ""]
    block += [f"- {name}: {text}" for name, text in statuses.items()]
    for table in range(3, 13):
        block += ["", f"### Published Table {table}: current component comparison", "", markdown(primary(summary, table)), "",
                  f"Historical and matched paper-protocol variants: [generated Table {table}](generated/paper_table_{table:02}.md)."]
    report = root / "docs" / "final_report.md"
    original = report.read_text()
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
    destination = root / "presentation_pack" / "slides"
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "presentation.html").write_text(slides(root, summary, statuses))
    copy = root / "presentation_pack" / "report" / "final_report.md"
    copy.parent.mkdir(parents=True, exist_ok=True)
    copy.write_text(report.read_text())
    return summary
