from pathlib import Path

import pytest

import core.log
from core.schemas import RunEvent


# Step 1: writing 2 events must give 2 lines that can be read back.
def test_two_events_give_two_lines(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    monkeypatch.setattr(core.log, "RUNS_DIR", tmp_path)  # a temporary folder, not runs/
    first = RunEvent(ts="2026-12-13T10:00:00", run_id="test", state="FACT_GATE", kind="state")
    second = RunEvent(ts="2026-12-13T10:00:01", run_id="test", state="FACT_GATE", kind="status",
                      item_id="c1", data={"status": "approved"})

    core.log.write_event(first)
    core.log.write_event(second)

    lines = (tmp_path / "test" / "events.jsonl").read_text(encoding="utf-8").splitlines()
    assert [RunEvent.model_validate_json(line) for line in lines] == [first, second]
