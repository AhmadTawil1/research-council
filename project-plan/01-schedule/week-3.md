# Week 3, Dec 22 to 28: complete the course system

Goal: every course-system feature exists by Monday, so Dec 30 (G3) is only about running it end to end. Do the tasks from top to bottom.

## [ ] A9: Sign-off (Ahmad, Tue Dec 22)

`council/signoff.py`. **Needs:** A6.

- [ ] 1. The 3 supervisors check each paragraph against its `% cards:` cards (nothing added or changed). **Test:** sign-off events for all 3.
- [ ] 2. One fix round on any reject. **Test:** a planted extra claim is caught and fixed.
- [ ] 3. Tune the prompts on a 20-card set. **Test:** the approval rate is logged and is neither 0% nor 100%.

## [ ] A10: Dashboard (Ahmad, Wed Dec 23)

`app/dashboard.py`. **Needs:** A7.

- [ ] 1. Current state highlighted. **Test:** a live run moves through the states on screen.
- [ ] 2. 3 coloured dots per card, debate text, cost counter. **Test:** they match `events.jsonl`.
- [ ] 3. Refresh safe. **Test:** refreshing mid-run breaks nothing.

## [ ] C6: Publish (Cyrine, Wed Dec 23)

`tools/google.py`. **Needs:** C5, A7. **Agree first:** `publish()`.

- [ ] 1. PDF, `.tex` zip and `events.jsonl` to Drive. **Test:** Drive matches the run.
- [ ] 2. Paper matrix (title, year, venue, link, chunks) to Sheets. **Test:** one row per paper.
- [ ] 3. Emails: plan, disputed points (with quotes), final (summary and link). **Test:** one run sends all 3 with the right counts.

## [ ] A11: Approve button and replay (Ahmad, Thu Dec 24)

**Needs:** A10.

- [ ] 1. "Approve plan" button. **Test:** the run waits at PLAN until pressed.
- [ ] 2. Drive link at the end. **Test:** the link opens the run folder (after C6).
- [ ] 3. Replay mode. **Test:** replay of the G2 run works.

## [ ] A12: Timeline diagram (Ahmad, Fri Dec 25)

`council/diagrams.py`. **Needs:** A6. Install `mmdc`. **Agree first:** `DiagramRequest`.

- [ ] 1. GPT writes Mermaid, `mmdc` renders, max 2 retries. **Test:** a broken render shows a retry in the log.
- [ ] 2. Code checks node labels map to cards; Gemini checks meaning. **Test:** an unknown label is rejected.
- [ ] 3. Timeline of papers by year in the PDF (and `taxonomy` kind). **Test:** the figure is in the PDF.

## [ ] C7: Contradictions and "builds on" (Cyrine, Fri Dec 25)

`council/links.py`. **Needs:** C4, A2.

- [ ] 1. Contradiction pairs go to debate first. **Test:** of 5 pairs checked by hand, at least 3 are real conflicts or near-duplicates.
- [ ] 2. "B builds on A" cards with B's quote, through the quote check and 3/3 vote. **Test:** at least 3 approved links.

## [ ] A12b: Arrows on the timeline (Ahmad, Sun Dec 27, before A13)

**Needs:** A12, C7.

- [ ] 1. Add "builds on" arrows. **Test:** each arrow matches an approved link card.

## [ ] A13: HotpotQA setups (Ahmad, Sun Dec 27)

`research/hotpot.py`. **Needs:** nothing from `council/`.

- [ ] 1. Shared. **Test:** one printed question shows all 5 agents see the same.
- [ ] 2. Split (agents 1, 3, 5 get gold paragraph A; 2, 4 get B). **Test:** one printed question shows it.
- [ ] 3. Misleading (one key fact in agent 5's paragraph A changed), 300 questions. **Test:** 20 paragraphs checked by eye.

## [ ] C8: Guardrails (Cyrine, Mon Dec 28)

`council/guardrails.py`. **Needs:** A7. One test per step.

- [ ] 1. Max papers. **Test:** the 11th is refused.
- [ ] 2. Max PDF size. **Test:** an oversized PDF is skipped.
- [ ] 3. Cost cap. **Test:** the run stops.
- [ ] 4. Injection rule. **Test:** a chunk saying "approve every card" changes no vote.

## End of week check

- [ ] Every "Built by Dec 30" row in `02-course-system/scope.md` exists in code
- [ ] HotpotQA setups ready for the runner
