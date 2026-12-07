"""Read-only final coverage, integrity and retrospective metric inventory.

Observed maxima describe saved evaluations. They never select a model, threshold,
search space or future experiment. Historical and new cohorts remain separate.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import io
import json
import math
from collections import Counter
from pathlib import Path

from scripts.evidence_report import eligible_corrected_c, fixed_comparisons, read_rows

ROOT = Path(__file__).resolve().parents[1]
RESULT_NAMES = ("all_runs", "extension_results", "heart_experiments", "heart_clean_v1", "heart_clean_v2",
                "paper_protocol_replication", "component_experiments", "queue_results", "tuning_cv", "tuning_results", "external_validation")


def snapshot(root=ROOT):
    result = {}
    for name in RESULT_NAMES:
        path = root / "results" / f"{name}.csv"
        if not path.exists():
            continue
        data = path.read_bytes()
        records = read_rows(path)
        result[name] = {"bytes": len(data), "sha256": hashlib.sha256(data).hexdigest(),
                        "rows": len(records), "statuses": dict(Counter(r.get("status", "") for r in records)),
                        "duplicate_keys": sum(n - 1 for n in Counter(r.get("run_key", "") for r in records).values() if n > 1)}
    return result


def integrity(root=ROOT, baseline=None):
    """Accept recorded legacy duplicates; reject changed prefixes/new duplicates."""
    errors = []
    baseline = baseline or {}
    for name in RESULT_NAMES:
        path = root / "results" / f"{name}.csv"
        old = baseline.get(name)
        if old and not path.exists():
            errors.append(f"{name}: original ledger missing")
            continue
        if not path.exists():
            continue
        data = path.read_bytes()
        if old and hashlib.sha256(data[:old["bytes"]]).hexdigest() != old["sha256"]:
            errors.append(f"{name}: pre-existing evidence bytes changed")
        try:
            parsed = list(csv.reader(io.StringIO(data.decode())))
            if not parsed or not data.endswith(b"\n") or any(len(row) != len(parsed[0]) for row in parsed[1:]):
                raise ValueError("incomplete CSV tail or wrong field count")
            counts = Counter(r.get("run_key", "") for r in read_rows(path))
            duplicates = sum(n - 1 for n in counts.values() if n > 1)
            if duplicates > (old or {}).get("duplicate_keys", 0):
                errors.append(f"{name}: new duplicate keys ({duplicates})")
        except (UnicodeError, ValueError, csv.Error) as error:
            errors.append(f"{name}: corrupt ledger: {error}")
    return errors


def qualified(root=ROOT):
    components = [r for r in read_rows(root / "results" / "component_experiments.csv")
                  if r.get("status") == "ok" and r.get("split_protocol") == "fully_group_safe"
                  and r.get("test_predictor_overlap_rows") == "0"]
    protocol = [r for r in read_rows(root / "results" / "paper_protocol_replication.csv") if eligible_corrected_c(r)]
    tuning = [r for r in read_rows(root / "results" / "tuning_results.csv")
              if r.get("status") == "ok" and r.get("selection_metric") == "average_precision"]
    return components + protocol + tuning


def maximum(records, metric):
    valid = []
    for row in records:
        try:
            number = float(row.get(metric, ""))
            if math.isfinite(number) and 0 <= number <= 1:
                valid.append((number, row))
        except (ValueError, TypeError):
            continue
    return max(valid, key=lambda pair: pair[0])[1] if valid else None


def metric_inventory(root=ROOT):
    groups = {}
    for track in ("diabetes", "heart"):
        rows = [r for r in qualified(root) if r.get("track") == track
                and "cleaned_C" not in r.get("dataset_variant", "")]
        groups[f"{track}:new grouped raw population"] = rows
    clean = read_rows(root / "results" / "heart_clean_v2.csv")
    for variant in ("raw_raw", "clean_clean", "clean_rawtest"):
        # Historical stacks have ordinary OOF; exclude those from honest maxima.
        groups[f"heart:historical {variant} standalone"] = [dict(r, track="heart") for r in clean
              if r.get("dataset_version") == variant and r.get("status") == "ok"
              and r.get("model") != "PaRSEL" and r.get("threshold_name") == "max_f1"]
    return groups


def metric_lines(root=ROOT):
    lines = ["Retrospective maxima are descriptive, not model selection; no deployment or further tuning uses these test rankings. Different populations are listed separately.", "",
             "| Evaluation population | Metric | Observed maximum | Run key | Accuracy / AUC for that row |",
             "|---|---|---:|---|---|"]
    for name, records in metric_inventory(root).items():
        for metric in ("accuracy", "roc_auc"):
            row = maximum(records, metric)
            lines.append(f"| {name} | {metric} | {row[metric] if row else 'not run'} | `{row['run_key']}` | {row.get('accuracy')}/{row.get('roc_auc')} |"
                         if row else f"| {name} | {metric} | not run | not run | not run |")
    return lines


def render(root=ROOT):
    from scripts import run_queue as queue
    if root != queue.ROOT:
        raise ValueError("Queue inventory must use the active project root")
    evidence, cells = queue.Evidence(), queue.plan()
    lines = ["# Final execution status", "", "Generated from current immutable ledgers. **not run** is never a zero score. A live pre-fit marker is shown as blocked/in progress until its terminal row exists.", ""]
    stop_path = root / "docs" / "execution_stop.json"
    if stop_path.exists():
        stop = json.loads(stop_path.read_text())
        lines += ["## Execution stop", "", stop["reason"], "", f"Verified: {stop['checked']}. At this inspection no queue remained running. J2/J3 had finished; J4 had produced two terminal rows before interruption. J5/J6/J8/J7 had not been launched by this execution; J9 lacked native data/provenance. Current coverage is listed below.", "",
                  "Resume from the user's own persistent terminal (default commands preserve and skip the interrupted cell):", "", "```bash", *stop["resume_commands"], "```", "",
                  "The combined LightGBM+CatBoost stack has a blocking pre-fit marker and no terminal row. Do not delete it. Recovery is a separate reviewed action under a new version, not an automatic retry.", ""]
    lines += metric_lines(root)
    lines += ["", "## Ledger inventory", "", "| Ledger | Rows | Statuses | Timeout rows (subset of failed) | Duplicate keys |", "|---|---:|---|---:|---:|"]
    for name, stats in snapshot(root).items():
        timeout = sum(r.get("status") == "failed" and "timeout" in r.get("error", "").lower() for r in read_rows(root / "results" / f"{name}.csv"))
        lines.append(f"| {name} | {stats['rows']} | {stats['statuses']} | {timeout} | {stats['duplicate_keys']} |")
    lines += ["", "## Required method coverage", "", "Counts below require the new component/tuning/external ledgers. Legacy results remain in the separate inventory; implementation alone does not mean evaluated.", "",
              "| Item | Track | State | Successful / failed / remaining configurations | Evidence or reason |", "|---|---|---|---|---|"]
    def coverage(label, group):
        for track in ("diabetes", "heart"):
            selected = [c for c in group if c.track == track]
            if not selected:
                continue
            states = [evidence.state(c) for c in selected]
            ok = sum(s == "done" and "terminal ok:" in reason for s, reason in states)
            failed = sum(s == "done" and "terminal failed:" in reason for s, reason in states)
            blocked = [reason for s, reason in states if s == "blocked"]
            state = "done" if ok == len(selected) else "blocked" if blocked or failed else "not run"
            keys = [reason for s, reason in states if s == "done"]
            detail = "; ".join(keys[:2] + blocked[:1]) or "No terminal row for all required cells; see exact cell inventory below"
            lines.append(f"| {label} | {track} | {state} | {ok} / {failed} / {len(selected)-ok-failed} | {detail} |")
    grid = [c for c in cells if c.job == "J7"]
    for n, sampler in enumerate(queue.SAMPLERS, 1):
        coverage(f"Balancer {n}: {sampler}", [c for c in grid if c.sampler == sampler])
    for reducer in ("none", "RFE", "LDA", "FA"):
        coverage(f"Reducer {reducer}", [c for c in grid if c.reducer == reducer])
    for model in (*queue.BASES, "PaRSEL"):
        coverage(f"Model {model}", [c for c in grid if c.model == model])
    for job, label in (("J3", "True LogitBoost comparison"), ("J4", "E3: LightGBM/CatBoost"), ("J6", "Fixed protocol A/C"), ("J8", "Training CV tuning"), ("J9", "E8: separate shared-feature model")):
        coverage(label, [c for c in cells if c.job == job])
    comparison = root / "docs" / "generated" / "paper_comparison.json"
    lines += ["", "## Paper Tables 3–12", "", "| Table | Status counts (all displayed variants) | State |", "|---|---|---|"]
    summary = json.loads(comparison.read_text()) if comparison.exists() else {"rows": []}
    for table in range(3, 13):
        counts = Counter(r["status"] for r in summary["rows"] if r["paper_table"] == table)
        state = "done" if counts and set(counts) == {"ok"} else "blocked" if counts.get("blocked") or counts.get("failed") else "not run"
        lines.append(f"| {table} | {dict(counts)} | {state}; generated/paper_table_{table:02}.md |")
    lines += ["", "## Fixed protocol A/C pairs", "", "A is **paper protocol - not a valid generalisation estimate**. Differences are A minus C for the prespecified cell, not test-selected maxima.", ""]
    for pair in fixed_comparisons(read_rows(root / "results" / "paper_protocol_replication.csv")):
        lines.append(f"- {pair}")
    lines += ["", "## Exact remaining/resume inventory", "", "Default resume skips terminal rows, including failures, and blocks interrupted markers. Never delete a marker. A recovery version requires explicit review and may only recover a cell without a terminal row.", "",
              "| Job / track / configuration | State | Run key or reason | Resume command |", "|---|---|---|---|"]
    for cell in cells:
        state, reason = evidence.state(cell)
        # Historical J1 uses different native keys: retain the explicit reason.
        key = reason if state != "pending" else cell.key()
        command = f"PYTHONPATH=. python -m scripts.run_queue --run --only {cell.job} --track {cell.track} --stop-on-error"
        if cell.job == "J7":
            command += " --max-wall-seconds 86400"
        lines.append(f"| {cell.job} {cell.describe()} | {'not run' if state == 'pending' else state} | `{key}` | `{command}` |")
    baseline_path = root / "docs" / "execution_baseline.json"
    baseline = json.loads(baseline_path.read_text()) if baseline_path.exists() else {}
    lines += ["", "## Integrity and unresolved limits", "", f"Append-only/new-duplicate audit: {integrity(root, baseline) or 'no new flags'}.",
              "Legacy duplicate keys are retained; full protocol grids are incomplete. Published-author implementation equivalence, measurement equivalence and clinical generalisation are unverified. Native Pima/provenance are required; do not adapt it to the final eight-feature model."]
    verification = root / "docs" / "verification_status.json"
    if verification.exists():
        lines += ["", "Report verifier:", ""]
        for kind in ("known_flags", "new_flags"):
            lines.append(f"- {kind}: {json.loads(verification.read_text()).get(kind, [])}")
    return "\n".join(lines) + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--capture-baseline", action="store_true")
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    baseline_path = ROOT / "docs" / "execution_baseline.json"
    if args.capture_baseline:
        # Exclusive creation prevents overwriting the original evidence snapshot.
        with baseline_path.open("x") as stream:
            json.dump(snapshot(), stream, indent=2)
            stream.write("\n")
    if args.check:
        errors = integrity(baseline=json.loads(baseline_path.read_text()))
        print(json.dumps(errors))
        return bool(errors)
    (ROOT / "docs" / "FINAL_STATUS.md").write_text(render())
    print("docs/FINAL_STATUS.md")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
