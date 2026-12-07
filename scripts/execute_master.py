"""Execute the authorised job order with audits, exports and local-only commits.

Run under tmux or setsid/nohup. Never retries a failed cell. After three
consecutive unsuccessful jobs, or any integrity/check failure, stop launching.
"""
from __future__ import annotations

import argparse
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

from scripts import final_status, run_queue

ROOT = Path(__file__).resolve().parents[1]
ORDER = ("J2", "J3", "J6", "J4", "J8", "J5", "J7", "J9")


def job_success(cells):
    evidence = run_queue.Evidence()
    states = [evidence.state(c) for c in cells]
    return bool(states) and all(state == "done" and "failed" not in reason for state, reason in states)


def command(*args, allow_flags=False):
    print("COMMAND:", " ".join(map(str, args)), flush=True)
    result = subprocess.run(args, cwd=ROOT, text=True, check=False)
    if result.returncode and not allow_flags:
        raise RuntimeError(f"Check/packaging failed ({result.returncode}): {args}")
    return result.returncode


def commit_paths():
    """Explicit allowlist excludes source data, archives, caches and config.json."""
    candidates = [ROOT / "docs", ROOT / "scripts", ROOT / "tests", ROOT / "Makefile", ROOT / "requirements-export.txt"]
    candidates += [ROOT / "presentation_pack" / "slides" / f"presentation.{ext}" for ext in ("html", "pdf")]
    candidates += [ROOT / "presentation_pack" / "report" / f"final_report.{ext}" for ext in ("md", "pdf", "docx")]
    candidates += [ROOT / "results" / f"{name}.csv" for name in final_status.RESULT_NAMES]
    candidates += [ROOT / "results" / name for name in ("component_attempts", "paper_protocol_attempts", "queue_attempts", "tuning_cv_attempts", "tuning_final_attempts", "tuning_manifests", "external_attempts")]
    # Individual tracked/untracked files, never recursive cache/zip additions.
    all_paths = []
    for path in candidates:
        entries = path.rglob("*") if path.is_dir() else [path]
        for entry in entries:
            if entry.is_file() and entry.suffix in {".py", ".md", ".json", ".csv", ".html", ".pdf", ".docx", ".txt"} and not any(p in entry.parts for p in ("__pycache__", ".pytest_cache", ".ruff_cache")):
                all_paths.append(str(entry.relative_to(ROOT)))
        if path.is_file() and path.name == "Makefile":
            all_paths.append("Makefile")
    return sorted(set(all_paths))


def boundary(job):
    baseline = json.loads((ROOT / "docs" / "execution_baseline.json").read_text())
    errors = final_status.integrity(ROOT, baseline)
    if errors:
        raise RuntimeError(f"LEDGER STOP: {errors}")
    command(sys.executable, "-m", "scripts.paper_comparison", "--refresh")
    command(sys.executable, "-m", "scripts.final_status")
    command(sys.executable, "-m", "pytest", "-q")
    command(str(ROOT / ".venv" / "bin" / "ruff"), "check", ".")
    verifier = subprocess.run([sys.executable, "-m", "scripts.verify_report_numbers"], cwd=ROOT, capture_output=True, text=True, check=False)
    print(verifier.stdout + verifier.stderr, flush=True)
    flags = [line[2:] for line in verifier.stdout.splitlines() if line.startswith("- ")]
    known = {"clean_v1 ledger has 68 duplicate run-key rows",
             "Paper-protocol report verification could not complete: Paper-protocol grid is incomplete: 59 of 1152 rows"}
    new_flags = [flag for flag in flags if flag not in known]
    (ROOT / "docs" / "verification_status.json").write_text(json.dumps({"job": job, "checked": run_queue.now(), "verifier_exit": verifier.returncode,
        "known_flags": [flag for flag in flags if flag in known], "new_flags": new_flags}, indent=2) + "\n")
    if new_flags or (verifier.returncode and not flags):
        raise RuntimeError(f"New report-verifier failure: {new_flags or verifier.stderr}")
    command(sys.executable, "-m", "scripts.export_deliverables")
    # Native append-only CSVs use CRLF. Preserve those evidence bytes.
    whitespace = "core.whitespace=blank-at-eol,blank-at-eof,space-before-tab,cr-at-eol"
    command("git", "-c", whitespace, "diff", "--check")
    paths = commit_paths()
    already_staged = subprocess.check_output(["git", "diff", "--cached", "--name-only"], cwd=ROOT, text=True).splitlines()
    if set(already_staged) - set(paths):
        raise RuntimeError("Staged files outside the authorised evidence/docs/scripts allowlist; preserving them")
    changes = subprocess.check_output(["git", "status", "--short", "--untracked-files=all", "--", *paths], cwd=ROOT, text=True)
    print("ELIGIBLE MODIFIED FILES BEFORE STAGING:\n" + changes, flush=True)
    command("git", "add", "--", *paths)
    command("git", "-c", whitespace, "diff", "--cached", "--check")
    staged = subprocess.check_output(["git", "diff", "--cached", "--name-only"], cwd=ROOT, text=True)
    print("STAGED BEFORE LOCAL COMMIT:\n" + staged, flush=True)
    if staged.strip():
        command("git", "commit", "-m", f"Record {job} execution evidence and refreshed deliverables")


def consecutive_failures(previous, success):
    return 0 if success else previous + 1


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--from-job", choices=ORDER, default="J6")
    parser.add_argument("--until-job", choices=ORDER, default="J9")
    parser.add_argument("--j7-wall-seconds", type=float, default=86400)
    parser.add_argument("--boundary-only", choices=ORDER)
    args = parser.parse_args(argv)
    if args.j7_wall_seconds <= 0 or ORDER.index(args.from_job) > ORDER.index(args.until_job):
        parser.error("Invalid execution range/budget")
    state_path = ROOT / "logs" / "master_state.json"
    failures = 0
    with run_queue.QueueLock(ROOT / "logs" / "master.lock"):
        if args.boundary_only:
            boundary(args.boundary_only)
            return 0
        for job in ORDER[ORDER.index(args.from_job):ORDER.index(args.until_job)+1]:
            if shutil.disk_usage(ROOT).free < 1024**3:
                raise RuntimeError("DISK STOP: less than 1 GiB free")
            cells = run_queue.selected(run_queue.plan(), only=job)
            if job == "J9":
                from scripts.external_validation import readiness
                reason = readiness(ROOT)
                if reason:
                    print(f"J9 BLOCKED: {reason}", flush=True)
                    (ROOT / "docs" / "FINAL_STATUS.md").write_text(final_status.render())
                    continue
            state = {"pid": os.getpid(), "job": job, "status": "running", "started": run_queue.now(), "consecutive_failures": failures}
            state_path.write_text(json.dumps(state, indent=2) + "\n")
            print(f"MASTER START {job}", flush=True)
            code = run_queue.run(cells, stop_on_error=True, max_wall_seconds=args.j7_wall_seconds if job == "J7" else None)
            if code == 130:
                print("MASTER STOP: interrupted, markers retained", flush=True)
                return code
            success = job_success(cells)
            failures = consecutive_failures(failures, success)
            state.update(status="done" if success else "incomplete", exit_code=code, ended=run_queue.now(), consecutive_failures=failures)
            state_path.write_text(json.dumps(state, indent=2) + "\n")
            boundary(job)
            print(f"MASTER END {job}: {state['status']} consecutive_failures={failures}", flush=True)
            if failures >= 3:
                print("MASTER STOP: three consecutive unsuccessful jobs; no retry", flush=True)
                return 2
        boundary("FINAL")
        return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (RuntimeError, ValueError) as error:
        print(f"MASTER STOP: {error}", file=sys.stderr, flush=True)
        raise SystemExit(2) from error
