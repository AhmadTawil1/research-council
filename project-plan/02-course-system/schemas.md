# Agreed data shapes and signatures

Added one step at a time. The code is in `core/schemas.py`.

## `ask()` (A1)

```python
def ask(provider: str, messages: list[dict], schema: type[BaseModel], *,
        purpose: Purpose, run_id: str = "dev") -> BaseModel: ...
```

- `provider`: `"gemini"`, `"gpt"` or `"claude"`
- `messages`: `{"role": "system" | "user" | "assistant", "content": str}`
- `purpose`: `plan`, `claim_cards`, `vote`, `debate`, `conclusions`, `writing`, `diagram`, `signoff` or `test`

## `CostRecord` (A1): one line in `runs/cost.jsonl`

`ts`, `run_id`, `purpose`, `provider`, `model`, `input_tokens`, `output_tokens`, `cost_usd`

## `RunEvent` (A2): one line in `runs/<run_id>/events.jsonl`

`ts`, `run_id`, `state`, `kind`, `item_id`, `data`

- `state`: one of the 10 states (`PLAN` to `PUBLISH`)
- `kind`: `state` (a stage started), `vote` (one supervisor voted), `status` (final decision on a claim)

## Voting shapes (A2)

| Shape | Fields |
| --- | --- |
| `Evidence` | `quote`, `chunk_id` |
| `Claim` | `id`, `text`, `evidence` (list), `author` |
| `Vote` (the model's answer) | `verdict` (`accept`, `revise`, `reject`), `quote`, `chunk_id`, `reason`, `new_text` |
| `CastVote` | `Vote` + `provider`, `round`, `counted` |
| `ConsensusResult` | `claim_id`, `status` (`approved`, `disputed`, `dropped`), `text`, `votes` |

`ClaimCard` (C4) will extend `Claim`.

## Voting functions (A2)

```python
def write_event(event: RunEvent) -> None: ...                 # core/log.py
def quote_check(quote: str, chunk_text: str) -> bool: ...     # core/quotecheck.py (C3)
def run_consensus(claim: Claim, *, get_chunk: Callable[[str], str | None],
                  run_id: str, state: State) -> ConsensusResult: ...
```

`get_chunk` returns a chunk's text, or `None` for an unknown id (`core/` never imports `council/`).

## Voting rules (A2)

1. The author does not vote on its own claim; its yes is assumed. Round 1: the other two vote blind. Then up to 3 debate rounds (rounds 2 to 4).
2. Both others accept: approved. Both others reject: dropped. Both end at once. Still mixed after round 4: disputed.
3. In a debate round the author answers first: it rewrites the text, or keeps it and argues in `reason`. The other two read that reply and vote again. An author who answers `reject` withdraws the claim (dropped).
4. A claim whose own quote fails the check is dropped before any vote (it still gets a `status` event).
5. A vote whose quote is not in its chunk, or an accept with no quote, counts as reject.
