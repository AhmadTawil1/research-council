"""Shared data shapes, added one step at a time as the team agrees them."""
from typing import Literal

from pydantic import BaseModel

# What a model call was for. Add a word here when a new kind of call appears.
Purpose = Literal["plan", "claim_cards", "vote", "debate", "conclusions",
                  "writing", "diagram", "signoff", "test"]


class CostRecord(BaseModel):  # one line in runs/cost.jsonl
    ts: str
    run_id: str
    purpose: Purpose
    provider: str
    model: str
    input_tokens: int
    output_tokens: int
    cost_usd: float  # estimate from LiteLLM's price list


# The 10 states of a run, in order.
State = Literal["PLAN", "SEARCH", "INDEX", "CARDS", "FACT_GATE", "CONCLUSIONS",
                "CONCLUSION_GATE", "WRITE", "SIGN_OFF", "PUBLISH"]
Provider = Literal["gemini", "gpt", "claude"]
Verdict = Literal["accept", "revise", "reject"]
Status = Literal["approved", "disputed", "dropped"]


class RunEvent(BaseModel):  # one line in runs/<run_id>/events.jsonl
    ts: str
    run_id: str
    state: State  # where in the run the line was written
    kind: Literal["state", "vote", "status"]  # what happened
    item_id: str = ""  # card or conclusion id
    data: dict = {}


class Evidence(BaseModel):
    quote: str
    chunk_id: str  # "paper_id#n"


class Claim(BaseModel):  # what gets voted on
    id: str
    text: str  # the fact or conclusion
    evidence: list[Evidence]  # a card has 1, a conclusion can have several
    author: Provider


class Vote(BaseModel):  # what a supervisor must answer
    verdict: Verdict
    quote: str  # "" if none
    chunk_id: str
    reason: str
    new_text: str  # "" if no rewrite


class CastVote(Vote):  # a vote plus what the code adds
    provider: Provider
    round: int
    counted: Verdict  # the verdict after the honesty rules


class ConsensusResult(BaseModel):
    claim_id: str
    status: Status
    text: str  # final wording
    votes: list[CastVote]
