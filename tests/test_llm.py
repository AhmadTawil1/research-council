from pathlib import Path

import pytest
from litellm.exceptions import ServiceUnavailableError
from pydantic import BaseModel

import core.llm
from core.llm import Reply, ask


# The shape of the answer we want: {"result": <a whole number>}
class Sum(BaseModel):
    result: int


QUESTION = [{"role": "user", "content": "What is 2+2?"}]


# A helper, not a test. We cannot make a real model fail on purpose, so we swap it
# for a fake one. Each call takes the next item in `replies`:
# a text is returned as the model's answer, an error is raised.
# The cost log goes to `tmp_path`, a temporary folder that pytest creates.
def fake_model(monkeypatch: pytest.MonkeyPatch, tmp_path: Path, replies: list) -> None:
    def next_reply(*request: object) -> Reply:
        reply = replies.pop(0)
        if isinstance(reply, Exception):
            raise reply
        return Reply(text=reply, input_tokens=10, output_tokens=5, cost_usd=0.001)

    monkeypatch.setattr(core.llm, "_call_model", next_reply)
    monkeypatch.setattr(core.llm, "COST_LOG", tmp_path / "cost.jsonl")
    monkeypatch.setattr(core.llm, "PAUSE_SECONDS", 0)  # no waiting during tests


# Step 3: two bad answers, then a good one. ask() must still succeed.
def test_retries_after_bad_answers(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    fake_model(monkeypatch, tmp_path, ["four", "four", '{"result": 4}'])
    assert ask("gemini", QUESTION, Sum, purpose="test").result == 4


# Step 3: the server is busy once, then answers. ask() must still succeed.
def test_retries_when_the_server_is_busy(monkeypatch: pytest.MonkeyPatch,
                                         tmp_path: Path) -> None:
    busy = ServiceUnavailableError("high demand", "gemini", "gemini-3.6-flash")
    fake_model(monkeypatch, tmp_path, [busy, '{"result": 4}'])
    assert ask("gemini", QUESTION, Sum, purpose="test").result == 4


# Step 3: three bad answers. ask() must give up with a clear error.
def test_gives_up_after_three_tries(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    fake_model(monkeypatch, tmp_path, ["four", "four", "four"])
    with pytest.raises(RuntimeError, match="failed 3 times"):
        ask("gemini", QUESTION, Sum, purpose="test")


# Step 4: 3 calls must give 3 lines in the cost log.
def test_every_call_is_logged(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    fake_model(monkeypatch, tmp_path, ['{"result": 4}'] * 3)
    for _ in range(3):
        ask("gemini", QUESTION, Sum, purpose="test")
    assert len((tmp_path / "cost.jsonl").read_text().splitlines()) == 3


# Step 4: a label that is not in the list ("voting" instead of "vote") is refused.
def test_unknown_purpose_is_refused() -> None:
    with pytest.raises(ValueError):
        ask("gemini", QUESTION, Sum, purpose="voting")


# Step 5: with a limit of 0, ask() must stop before calling the model.
# The reply list is empty, so the test would fail if a call were made.
def test_stops_at_the_cost_limit(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    fake_model(monkeypatch, tmp_path, [])
    monkeypatch.setenv("MAX_RUN_USD", "0")
    with pytest.raises(RuntimeError, match="cost limit"):
        ask("gemini", QUESTION, Sum, purpose="test")


# Step 5: each run has its own total. Every fake call costs $0.001.
def test_limit_is_per_run(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    fake_model(monkeypatch, tmp_path, ['{"result": 4}'] * 2)
    monkeypatch.setenv("MAX_RUN_USD", "0.001")
    ask("gemini", QUESTION, Sum, purpose="test", run_id="run1")      # works
    with pytest.raises(RuntimeError, match="cost limit"):
        ask("gemini", QUESTION, Sum, purpose="test", run_id="run1")  # run1 is full
    ask("gemini", QUESTION, Sum, purpose="test", run_id="run2")      # run2 still works


# Steps 1 and 2: do all 3 real models answer 2+2 in that shape?
# "parametrize" runs this same test 3 times, once for each name in the list.
# "live" means it calls the real models, so it only runs with: uv run pytest -m live
@pytest.mark.live
@pytest.mark.parametrize("provider", ["gemini", "gpt", "claude"])
def test_model_adds_two_and_two(provider: str) -> None:
    answer = ask(provider, QUESTION, Sum, purpose="test")   # 1. ask the model
    assert answer.result == 4                               # 2. check the answer
