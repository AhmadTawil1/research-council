# Week 4, Dec 29 to Jan 4: integrate and start evaluation

Goal: G3 on Wednesday (feature freeze), then the course evaluation and the research grid. Do the tasks from top to bottom.

## [ ] A14: Research runner (Ahmad, Tue Dec 29)

`research/runner.py`. **Needs:** A1, A2, C3, A13. **Agree first:** `AgentAnswer`, `RunConfig`.

- [ ] 0. Add the `"vllm"` provider to `ask()` (moved from A1). **Test:** a fake local server answers, then the real one.
- [ ] 1. 5 agents, 3 rounds, debate, on vLLM. **Test:** a 5-question dry run works.
- [ ] 2. Debate with quote check, through `run_consensus()`. **Test:** a bad quote is caught.
- [ ] 3. Resume from the last saved question. **Test:** stop and restart; no question is lost or repeated.
- [ ] 4. Launch seed 1. **Test:** 6 result files fill (3 setups x 2 methods; vote is round 0).

## [ ] T1: Full demo runs (Both, Wed Dec 30, G3)

**Needs:** all A and C tasks up to here.

- [ ] 1. 2 full runs on the demo topic. **Test:** each under 15 minutes and $0.50.
- [ ] 2. Go through the checks in `05-demo-and-presentation/demo-script.md`. **Test:** each passes or has a GitHub issue with an owner.
- [ ] 3. Feature freeze: only fixes from now on.

## [ ] A15: Fix my T1 issues (Ahmad, Thu Dec 31)

- [ ] 1. Orchestrator, writer, sign-off, dashboard, diagrams. **Test:** your issues are closed.

## [ ] A16: Seeds 2 and 3 (Ahmad, Fri Jan 1)

**Needs:** A14.

- [ ] 1. Check seed 1. **Test:** 6 files with 300 lines each.
- [ ] 2. Launch seeds 2 and 3. **Test:** 12 more files fill.

## [ ] C9: Evaluation script (Cyrine, Fri Jan 1)

`eval/council_eval.py`. **Needs:** T1.

- [ ] 1. Fix your T1 issues. **Test:** closed.
- [ ] 2. From `events.jsonl` and the card store: quote pass rate, approved / disputed / dropped, rounds to agree, cost, time. **Test:** it prints the table for the two T1 runs.

## [ ] A17: Scoring code (Ahmad, Sun Jan 3)

`research/score.py`. **Needs:** A16 seed 1.

- [ ] 1. EM, F1, gap closed, misinformation spread, flips. **Test:** numbers recomputed from raw files match.
- [ ] 2. 95% bootstrap CI, McNemar with Holm. **Test:** the seed 1 table is done.

## [ ] C10: Course evaluation (Cyrine, Mon Jan 4)

**Needs:** C9.

- [ ] 1. Run 5 topics. **Test:** 5 runs, total under $2.50.
- [ ] 2. Save the table. **Test:** `results/council_eval.md` exists.

## End of week check

- [ ] G3 passed
- [ ] 18 research result files complete or filling
- [ ] Course evaluation table saved
