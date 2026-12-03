"""Read saved fit_seconds only; report historical durations, never run a fit."""
from __future__ import annotations

import csv
import hashlib
import statistics
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def timing_snapshot():
    groups = defaultdict(list)
    sources = {}
    for name in ("heart_clean_v2", "paper_protocol_replication"):
        path = ROOT / "results" / f"{name}.csv"
        sources[name] = hashlib.sha256(path.read_bytes()).hexdigest()
        with path.open(newline="") as stream:
            for row in csv.DictReader(stream):
                if row["status"] != "ok" or not row.get("fit_seconds"):
                    continue
                if name == "heart_clean_v2" and row.get("threshold_name") != "max_f1":
                    continue
                key = (name, row.get("track", "heart"), row["model"], row["reducer"])
                groups[key].append({"run_key": row["run_key"], "fit_seconds": float(row["fit_seconds"])})
    return {"source_sha256": sources, "groups": [
        {"ledger": key[0], "track": key[1], "model": key[2], "reducer": key[3],
         "n": len(rows), "minimum_seconds": min(r["fit_seconds"] for r in rows),
         "median_seconds": statistics.median(r["fit_seconds"] for r in rows),
         "maximum_seconds": max(r["fit_seconds"] for r in rows), "rows": rows}
        for key, rows in sorted(groups.items())]}


def markdown(snapshot):
    lines = ["| Ledger | Track | Model | Reducer | n | Median seconds/row | Observed range (s) |",
             "|---|---|---|---|---:|---:|---:|"]
    for row in snapshot["groups"]:
        lines.append(f"| {row['ledger']} | {row['track']} | {row['model']} | {row['reducer']} | {row['n']} | "
                     f"{row['median_seconds']:.3f} | {row['minimum_seconds']:.3f}–{row['maximum_seconds']:.3f} |")
    return "\n".join(lines)


if __name__ == "__main__":
    print(markdown(timing_snapshot()))
