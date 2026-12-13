from pathlib import Path

import pytest

import core.consensus
import core.log
from core.consensus import run_consensus
from core.schemas import Claim, Evidence, RunEvent, Vote

# A made-up chunk of a paper, and a claim that quotes it.
QUOTE = "Majority voting accounts for most of the gains."
CHUNKS = {"paperB#4": f"We ran five agents. {QUOTE} Debate added little."}
CLAIM = Claim(id="c1", text="Voting explains most of the gain of debate.", author="gemini",
              evidence=[Evidence(quote=QUOTE, chunk_id="paperB#4")])


# Runs before every test here: the log goes to a temporary folder, not to runs/.
@pytest.fixture(autouse=True)
def temporary_log(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    monkeypatch.setattr(core.log, "RUNS_DIR", tmp_path)


# A helper: the answer of a fake supervisor.
def answer(verdict: str, reason: str = "because", new_text: str = "") -> Vote:
    return Vote(verdict=verdict, quote=QUOTE, chunk_id="paperB#4", reason=reason,
                new_text=new_text)


# Step 2: the author is not asked, the other 2 vote blind, and 2 accepts give "approved".
def test_blind_round_with_2_accepts_is_approved(monkeypatch: pytest.MonkeyPatch) -> None:
    shown = []  # what each supervisor was shown

    # A fake supervisor in place of the real models: it saves what it was shown,
    # then accepts, with a reason we can search for.
    def fake_ask(provider: str, messages: list[dict], schema: type, **extra: str) -> Vote:
        shown.append(str(messages))
        return answer("accept", reason=f"secret reason of {provider}")

    monkeypatch.setattr(core.consensus, "ask", fake_ask)

    result = run_consensus(CLAIM, get_chunk=CHUNKS.get, run_id="test", state="FACT_GATE")

    assert [vote.provider for vote in result.votes] == ["gpt", "claude"]  # gemini wrote it
    assert not any("secret reason" in text for text in shown)  # nobody saw another vote
    assert result.status == "approved"


# Step 3: 2 accepts (one is the author) against 1 revise gives "disputed" after 3 debate rounds.
def test_two_to_one_is_disputed(monkeypatch: pytest.MonkeyPatch) -> None:
    def fake_ask(provider: str, messages: list[dict], schema: type, **extra: str) -> Vote:
        return answer("revise" if provider == "claude" else "accept")

    monkeypatch.setattr(core.consensus, "ask", fake_ask)

    result = run_consensus(CLAIM, get_chunk=CHUNKS.get, run_id="test", state="FACT_GATE")

    assert result.status == "disputed"
    assert len(result.votes) == 11  # 2 blind votes, then 3 rounds of 3


# Step 3: the author rewrites the claim in the debate, then the others accept the new wording.
def test_author_can_rewrite_the_claim(monkeypatch: pytest.MonkeyPatch) -> None:
    new_wording = "Voting explains most of the gain when agents are identical."

    # Claude accepts only once it is shown the new wording.
    def fake_ask(provider: str, messages: list[dict], schema: type, **extra: str) -> Vote:
        if provider == "gemini" and extra["purpose"] == "debate":  # gemini is the author
            return answer("accept", new_text=new_wording)
        if provider == "claude" and new_wording not in messages[1]["content"]:
            return answer("revise")
        return answer("accept")

    monkeypatch.setattr(core.consensus, "ask", fake_ask)

    result = run_consensus(CLAIM, get_chunk=CHUNKS.get, run_id="test", state="FACT_GATE")

    assert result.status == "approved"
    assert result.text == new_wording
    assert len(result.votes) == 5  # 2 blind votes and 1 debate round


# The author keeps the text and argues. Claude reads the argument before voting again.
def test_author_can_argue_without_rewriting(monkeypatch: pytest.MonkeyPatch) -> None:
    def fake_ask(provider: str, messages: list[dict], schema: type, **extra: str) -> Vote:
        if provider == "gemini":  # the author
            return answer("accept", reason="all the agents were identical")
        if provider == "claude" and "identical" not in messages[1]["content"]:
            return answer("revise")
        return answer("accept")

    monkeypatch.setattr(core.consensus, "ask", fake_ask)

    result = run_consensus(CLAIM, get_chunk=CHUNKS.get, run_id="test", state="FACT_GATE")

    assert result.status == "approved"
    assert result.text == CLAIM.text  # not rewritten
    assert len(result.votes) == 5


# The author agrees it was wrong: the claim is dropped and the others are not asked again.
def test_author_can_withdraw_the_claim(monkeypatch: pytest.MonkeyPatch) -> None:
    def fake_ask(provider: str, messages: list[dict], schema: type, **extra: str) -> Vote:
        if provider == "gemini":
            return answer("reject")
        return answer("revise" if provider == "claude" else "accept")

    monkeypatch.setattr(core.consensus, "ask", fake_ask)

    result = run_consensus(CLAIM, get_chunk=CHUNKS.get, run_id="test", state="FACT_GATE")

    assert result.status == "dropped"
    assert len(result.votes) == 3  # 2 blind votes and the author's withdrawal


# Step 4: a claim whose quote is not in the paper is dropped before anyone votes.
def test_made_up_quote_is_dropped(monkeypatch: pytest.MonkeyPatch) -> None:
    fake_quote = Evidence(quote="Debate always wins.", chunk_id="paperB#4")
    claim = CLAIM.model_copy(update={"evidence": [fake_quote]})
    monkeypatch.setattr(core.consensus, "ask", None)  # asking a model would crash the test

    result = run_consensus(claim, get_chunk=CHUNKS.get, run_id="test", state="FACT_GATE")

    assert result.status == "dropped"
    assert result.votes == []


# Step 4: an accept with no quote, or with a made-up one, counts as reject.
def test_accept_without_a_real_quote_counts_as_reject(monkeypatch: pytest.MonkeyPatch) -> None:
    def fake_ask(provider: str, messages: list[dict], schema: type, **extra: str) -> Vote:
        quote = "" if provider == "gpt" else "Debate always wins."
        return Vote(verdict="accept", quote=quote, chunk_id="paperB#4", reason="trust me",
                    new_text="")

    monkeypatch.setattr(core.consensus, "ask", fake_ask)

    result = run_consensus(CLAIM, get_chunk=CHUNKS.get, run_id="test", state="FACT_GATE")

    assert all(vote.verdict == "accept" and vote.counted == "reject" for vote in result.votes)
    assert result.status == "dropped"


# Step 5: one "vote" line per vote, then one "status" line with the decision.
def test_every_vote_is_logged(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    def fake_ask(provider: str, messages: list[dict], schema: type, **extra: str) -> Vote:
        return answer("revise" if provider == "claude" else "accept")

    monkeypatch.setattr(core.consensus, "ask", fake_ask)

    result = run_consensus(CLAIM, get_chunk=CHUNKS.get, run_id="test", state="FACT_GATE")

    lines = (tmp_path / "test" / "events.jsonl").read_text(encoding="utf-8").splitlines()
    events = [RunEvent.model_validate_json(line) for line in lines]
    assert len([event for event in events if event.kind == "vote"]) == len(result.votes)
    assert events[-1].kind == "status"
    assert events[-1].data["status"] == "disputed"
