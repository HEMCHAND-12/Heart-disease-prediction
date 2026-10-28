from __future__ import annotations

import csv
from pathlib import Path

from scripts.heart_clean_v2 import LEDGER_COLUMNS, _append


def test_clean_v2_rejects_a_duplicate_attempt_key(tmp_path: Path, monkeypatch) -> None:
    ledger = tmp_path / "ledger.csv"
    monkeypatch.setattr("scripts.heart_clean_v2.LEDGER", ledger)
    row = {name: "" for name in LEDGER_COLUMNS}
    row.update({"run_key": "unique", "status": "started"})
    _append(row)
    try:
        _append(row)
    except ValueError as error:
        assert "Duplicate clean_v2 run key" in str(error)
    else:
        raise AssertionError("duplicate key was accepted")
    assert len(list(csv.DictReader(ledger.open()))) == 1
