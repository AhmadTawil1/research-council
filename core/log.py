"""Run log: events.jsonl. Owner: Ahmad (D)."""
from pathlib import Path

from core.schemas import RunEvent

RUNS_DIR = Path("runs")


def write_event(event: RunEvent) -> None:
    """Add one line to runs/<run_id>/events.jsonl."""
    path = RUNS_DIR / event.run_id / "events.jsonl"
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a", encoding="utf-8") as file:
        file.write(event.model_dump_json() + "\n")
