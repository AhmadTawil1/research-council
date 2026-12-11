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
