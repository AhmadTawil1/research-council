"""One entry point for every model call. Owner: Ahmad (A1)."""
import os
import time
from datetime import datetime, timezone
from pathlib import Path
from typing import NamedTuple, get_args

from dotenv import load_dotenv
from litellm import completion, completion_cost
from litellm.exceptions import (APIConnectionError, InternalServerError, RateLimitError,
                                ServiceUnavailableError, Timeout)
from pydantic import BaseModel, ValidationError

from core.schemas import CostRecord, Purpose

MODELS = {
    "gemini": "gemini/gemini-3.6-flash",
    "gpt": "openai/gpt-6-luna",
    "claude": "anthropic/claude-haiku-5-5",
}
ATTEMPTS = 3  # the first try and 2 retries
PAUSE_SECONDS = 5  # wait before retrying a busy server, longer each time
SERVER_BUSY = (APIConnectionError, InternalServerError, RateLimitError,
               ServiceUnavailableError, Timeout)
COST_LOG = Path("runs/cost.jsonl")


class Reply(NamedTuple):
    text: str
    input_tokens: int
    output_tokens: int
    cost_usd: float


def ask(provider: str, messages: list[dict], schema: type[BaseModel], *,
        purpose: Purpose, run_id: str = "dev") -> BaseModel:
    """Send {"role", "content"} messages and return a validated `schema` object."""
    if provider not in MODELS:
        raise ValueError(f"unknown provider: {provider}")
    if purpose not in get_args(Purpose):
        raise ValueError(f"unknown purpose: {purpose}")
    load_dotenv()  # LiteLLM reads each provider's API key from the environment
    for attempt in range(1, ATTEMPTS + 1):
        _check_budget(run_id)  # before every call, retries included
        try:
            reply = _call_model(provider, messages, schema)
            _log_cost(reply, provider, purpose, run_id)  # a bad answer costs money too
            return schema.model_validate_json(reply.text)
        except ValidationError as error:  # badly formed answer: ask again at once
            last_error: Exception = error
        except SERVER_BUSY as error:
            last_error = error
            if attempt < ATTEMPTS:
                time.sleep(PAUSE_SECONDS * attempt)
    raise RuntimeError(f"{provider} failed {ATTEMPTS} times: {last_error}") from last_error


def _check_budget(run_id: str) -> None:
    """Stop the run once it has spent MAX_RUN_USD."""
    limit = float(os.getenv("MAX_RUN_USD") or 0.50)
    spent = _spent(run_id)
    if spent >= limit:
        raise RuntimeError(f'run "{run_id}" reached its cost limit: '
                           f"spent ${spent:.4f} of ${limit:.2f}")


def _spent(run_id: str) -> float:
    """What this run has cost so far. "dev" counts only today (UTC)."""
    if not COST_LOG.exists():
        return 0.0
    today = datetime.now(timezone.utc).date().isoformat()
    lines = COST_LOG.read_text(encoding="utf-8").splitlines()
    records = [CostRecord.model_validate_json(line) for line in lines]
    return sum(record.cost_usd for record in records
               if record.run_id == run_id and (run_id != "dev" or record.ts.startswith(today)))


def _call_model(provider: str, messages: list[dict], schema: type[BaseModel]) -> Reply:
    """One call to the model: its raw answer and what it used."""
    response = completion(model=MODELS[provider], messages=messages, response_format=schema,
                          max_retries=0)  # ask() does the retrying
    return Reply(text=response.choices[0].message.content or "",
                 input_tokens=response.usage.prompt_tokens,
                 output_tokens=response.usage.completion_tokens,
                 cost_usd=completion_cost(completion_response=response))


def _log_cost(reply: Reply, provider: str, purpose: Purpose, run_id: str) -> None:
    record = CostRecord(ts=datetime.now(timezone.utc).isoformat(), run_id=run_id,
                        purpose=purpose, provider=provider, model=MODELS[provider],
                        input_tokens=reply.input_tokens, output_tokens=reply.output_tokens,
                        cost_usd=reply.cost_usd)
    COST_LOG.parent.mkdir(parents=True, exist_ok=True)
    with COST_LOG.open("a", encoding="utf-8") as file:
        file.write(record.model_dump_json() + "\n")
