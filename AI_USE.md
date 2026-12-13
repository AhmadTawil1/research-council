# AI use

| Date | Ticket | What Claude Code wrote | What the human changed |
| --- | --- | --- | --- |
| 2026-12-10 | D | Repo skeleton: folders, placeholder modules, import test, project config; step-by-step and no-git rules in `CLAUDE.md` | |
| 2026-12-11 | A1 | `core/llm.py` (`ask()` through LiteLLM: 3 providers, retries, cost log, cost limit), `CostRecord` in `core/schemas.py`, tests | Chose LiteLLM and the `purpose` label; vLLM postponed to A14 |
| 2026-12-13 | A2 | `core/log.py`, `core/consensus.py` (blind vote, debate rounds, quote rule, event log), voting shapes in `core/schemas.py`, tests | Agreed the data shapes and voting rules |
| 2026-12-13 | A2 (change) | Author no longer votes on its own claim: `core/consensus.py`, tests, voting rules in `schemas.md` and `how-a-run-works.md` | Asked for the rule change and agreed the details |
