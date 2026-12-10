# Weeks and gates

7 weeks, Dec 8, 2026 to Jan 21, 2027. Ahmad works Tue, Wed, Thu, Fri, Sun; Cyrine works Wed, Fri, Mon. Every session is 2 hours with one main ticket (`b` tickets are short connecting steps). A ticket is done only when all its tests pass.

Ticket ids: **P / A** = Ahmad, **C** = Cyrine, **D / T** = together.

| Week | Dates | Ahmad | Cyrine | Gate |
| --- | --- | --- | --- | --- |
| 1 | Dec 8 to 14 | Prepare, design, LLM client, consensus engine, reproduction run 1 | Design, paper search MCP, RAG index | **G1 Wed Dec 9:** design agreed, repo skeleton with stubs |
| 2 | Dec 15 to 21 | Orchestrator, conclusions, writer, integration, reproduction run 2 | Quote check, claim cards, Google tools | **G2 Fri Dec 18:** first full run, topic to PDF |
| 3 | Dec 22 to 28 | Sign-off, dashboard, diagram tool, HotpotQA setups | Real `publish()`, contradiction pairs and "builds on" links, guardrails | - |
| 4 | Dec 29 to Jan 4 | Research runner and runs (3 seeds), fixes, scoring code | Integration, evaluation script, course evaluation on 5 topics | **G3 Wed Dec 30:** course system feature-complete |
| 5 | Jan 5 to 11 | Research tables, statistics, figures, paper draft | Hand-check of cards, README, research data audit | **G4 Fri Jan 8:** numbers frozen |
| 6 | Jan 12 to 18 | Slides, paper draft, fixes, replay file | Slides, backup demo video | **G5 Fri Jan 15:** first timed rehearsal |
| 7 | Jan 19 to 21 | Final run-through | Final rehearsal | **G6 Wed Jan 20:** final rehearsal |

## How to follow the week files

1. Open the current week and take your first unticked task whose **Needs** are all ticked.
2. If the task says **Agree first**, settle those shapes before any code.
3. Build one step, run its **Test**, and tick it only when it passes. Then start the next step.
4. When all steps are ticked, tick the task title.

Dates are targets; the order and the **Needs** lines are what count.

## Session count

| Person | Sessions | Of which joint |
| --- | --- | --- |
| Ahmad | 32 | D, T1, T2, T3, T4 |
| Cyrine | 19 | D, T1, T2, T3, T4 |

## Rules for the calendar

- Colab runs keep going between sessions, so GPU time does not use session time.
- If a holiday or exam falls on a session day, move the session to the nearest free day in the same week. Gates do not move.
- A ticket not finished in its session follows the cut order in `06-rules/risks.md`.
