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
