# Context: week 1 (Dec 8 to 14)

What was actually done, and why. Read this before starting new work. Plans are in `01-schedule/week-1.md`; this file records what happened.

## Ahmad

### P1: Accounts and keys (done, Dec 8 to 9)
- Private GitHub repo created, Cyrine invited.
- OpenAI, Gemini and Anthropic keys created with spending limits, all stored in `.env` (git-ignored). `.env.example` shows the names.
- Two candidate demo topics picked (final choice to be agreed with Cyrine), saved in `04-meetings/dec-9-system-design.md`:
  1. "Does multi-agent debate improve LLM reasoning?" (main)
  2. "Can LLMs reason with fewer tokens without losing accuracy?" (efficiency)

### D: Repo structure (done, Dec 9 to 10)
- Folders, placeholder modules, `pyproject.toml`, `tests/test_structure.py` (imports every module). G1 passed.
- Working rules set: build one small step, test it, wait; schemas decided step by step; the team does all git/GitHub.

### A1: `ask()` in `core/llm.py` (done for the course part, Dec 10 to 11)
- **One package for all models: LiteLLM** (`1.108.20`, pinned). Decided because three separate SDKs were too hard for a two-person team. Compromised LiteLLM versions existed (1.82.7, 1.82.8, 1.107.0), so never upgrade without checking. If the lecturer requires the direct OpenAI SDK, ask (noted in `course-topics.md`).
- Signature: `ask(provider, messages, schema, *, purpose, run_id="dev") -> BaseModel`. Providers: `gemini`, `gpt`, `claude`. `purpose` says why the call was made (plan, claim_cards, vote, debate, conclusions, writing, diagram, signoff, test) and is stored in the cost log.
- Models (small and cheap on purpose): `gemini/gemini-3.6-flash` (free tier; 3.8-flash kept returning 503), `openai/gpt-6-luna`, `anthropic/claude-haiku-5-5`.
- Behaviour: up to 3 attempts. A bad (non-schema) answer is retried at once; a busy server waits 5 s, then 10 s. After 3 failures it raises a clear error.
- Cost: every call appends a `CostRecord` to `runs/cost.jsonl`. Before each call `ask()` stops if the run has reached `MAX_RUN_USD` (default 0.50). The limit is per `run_id`; the default `"dev"` counts only today's calls.
- Gemini's logged cost is LiteLLM's list-price estimate, but the free tier is not charged. The estimate still counts toward the limit.
- Tests (`tests/test_llm.py`): 8 offline tests with a fake model, 3 live tests (one per provider, marked `live`, skipped by default). All passed. Run live ones with `uv run pytest -m live`.
- `CostRecord` and `Purpose` are in `core/schemas.py`; both are also in `02-course-system/schemas.md`. They are the only agreed shapes so far.
- Postponed: the vLLM provider moved to A14 (research).

### Decisions that affect later work
- **Orchestrator: LangGraph** (decided Dec 13, replaces Microsoft Agent Framework). The run is a graph of states with a debate loop and branches, which is what LangGraph is built for. It only orders the states; model calls still go through `ask()`. Not installed yet: add it with `uv add` (pinned) at A4. Fallback stays a plain state machine.
- **Writer model:** start with the small models. If the review is not good, run the final writing once with a stronger model (e.g. Claude Opus) on the same approved cards and compare quality and cost (ticket A6). No code change until then.
- **Course part first.** Research tickets (A3 and the Colab runs) are postponed, but they take many hours, so come back to them before the Jan 8 freeze.
- `schemas.md` stays empty except for agreed shapes; do not pre-fill it.

### A2: Voting engine (done, Dec 13)
- Shapes and voting rules agreed: `RunEvent`, `Evidence`, `Claim`, `Vote`, `CastVote`, `ConsensusResult`, the three signatures and 5 voting rules. All in `02-course-system/schemas.md`.
- `quote_check(quote, chunk_text) -> bool` only compares two strings; `run_consensus()` gets the chunk text through a `get_chunk` function passed by the caller. This is what C3 has to build.
- Step 1 done: `core/log.py` (`write_event()`), test in `tests/test_log.py`.
- Step 2 done: blind round 1 in `core/consensus.py`, test with a fake supervisor in `tests/test_consensus.py`.
- Step 3 done: up to 3 debate rounds, the author answers first and may rewrite, 3 rejects give dropped. Detail: the author is told that its verdict judges its new wording.
- Step 4 done: quote rule. A claim is dropped unless every evidence quote passes. `quote_check()` in `core/consensus.py` is a temporary stand-in (exact substring) until ticket A2b.
- Step 5 done: one `vote` event per vote and one `status` event per claim.
- Tested with fake supervisors only; no run with the real models yet.
- Rule change (Dec 13, agreed): the author no longer votes on its own claim; its yes is assumed. Why: a model judging its own text is likely biased, and round 1 is one call cheaper.
  - Round 1: the other two vote blind. Both accept = approved, both reject = dropped (also in debate rounds).
  - Debate: the author answers first (rewrite, or keep and argue); the others read that reply in the same round. `reject` from the author withdraws the claim.
  - Conclusions (A5) follow the same rule. In the A5 test, "rejected by at least 2 supervisors" now means both non-authors.

## Cyrine
Nothing recorded yet. C1 (paper search) and C2 (search index) are next for her. Cyrine needs to: `git pull`, `uv sync`, create her own `.env`, and learn that `ask()` now needs a `purpose`.

## Not done yet
- A2b (connect the real `quote_check`, needs C3).
- C1, C2 (Cyrine); A3 (research, postponed).

## Open questions
- Does LiteLLM count as the course's "OpenAI SDK" topic? Is LangGraph allowed, or does the course require a specific framework (Microsoft Agent Framework, CrewAI, AutoGen)?
- Final demo topic (with Cyrine).
