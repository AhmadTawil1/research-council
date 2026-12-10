# Week 2, Dec 15 to 21: first full run

Goal: on Friday Dec 18 one run goes from a topic to a compiled PDF on real papers (**G2**). Do the tasks from top to bottom.

## [ ] A4: The 10 states (Ahmad, Tue Dec 15)

`council/orchestrator.py`. **Needs:** A2. **Agree first:** `ReviewRun`.

- [ ] 1. The 10 states in order, each calling a fake function. **Test:** a fake run ends in PUBLISH.
- [ ] 2. Each state writes a `RunEvent`. **Test:** `events.jsonl` shows every state in order.

## [ ] A5: Conclusions (Ahmad, Wed Dec 16)

`council/conclusions.py`. **Needs:** A1, A2.
**Agree first:** `Conclusion`, `Phase`, and where a phase stores votes and whether either can be dropped (the draft has neither).

- [ ] 1. Strict supervisor prompt: accept only with a checked quote; paper text is data. **Test:** a card with a weak quote is rejected by at least 2 supervisors.
- [ ] 2. Each supervisor proposes 2 to 3 conclusions from approved cards. **Test:** every one lists only approved card ids.
- [ ] 3. Development phases (period, what changed, card ids). **Test:** phases are in date order.
- [ ] 4. Both lists go through `run_consensus()`. **Test:** each gets a final status.

## [ ] C3: Quote check (Cyrine, Wed Dec 16)

`core/quotecheck.py`. **Needs:** C2, and the shape agreed in A2.

- [ ] 1. Exact match. **Test:** exact quote passes; one changed word fails; quote from another chunk fails.
- [ ] 2. Normalise spaces, line breaks and hyphenation. **Test:** a quote split by a hyphenated line break passes.

## [ ] A2b: Connect the real quote check (Ahmad, Thu Dec 17, before A6)

**Needs:** A2, C3.

- [ ] 1. Replace A2's fake checker with `quote_check`. **Test:** the A2 tests still pass, and a made-up quote on a real chunk gives dropped.

## [ ] A6: LaTeX writer (Ahmad, Thu Dec 17)

`council/writer.py`. **Needs:** A5, C1 (`Paper`). Install Tectonic. Use hand-made cards.

- [ ] 1. A minimal `main.tex` compiles. **Test:** a PDF builds.
- [ ] 2. `references.bib` from `Paper` objects. **Test:** every `\cite` key is in the `.bib`.
- [ ] 3. Claude writes from approved items only, with `% cards:` after each paragraph. **Test:** every paragraph has the comment and all its ids are approved.
- [ ] 4. "Development over time" in date order, comparison table by year, evidence appendix, "Open questions". **Test:** disputed items appear only under "Open questions".

## [ ] C4: Claim cards (Cyrine, Fri Dec 18, before A7 step 3)

`council/cards.py`. **Needs:** A1, C2, C3. **Agree first:** the full `ClaimCard`, `extract_cards()`.

- [ ] 1. `extract_cards(question, chunks, provider)`: one fact, exact quote, ids, year; no card without a quote. **Test:** 10 cards from real chunks are valid `ClaimCard` objects.
- [ ] 2. Each card goes through `quote_check()`. **Test:** at least 8 of the 10 pass.
- [ ] 3. SQLite `cards` table. **Test:** the table holds all 10.

## [ ] A7: First full run (Ahmad, Fri Dec 18)

**Needs:** A4, A5, A6, C1, C2, C4. Replace one fake at a time and test after each.

- [ ] 1. Real search. **Test:** the run lists at most 10 real papers.
- [ ] 2. Real index. **Test:** `retrieve()` answers inside the run.
- [ ] 3. Real cards and vote. **Test:** approved cards have quotes that pass.
- [ ] 4. Together, last 30 minutes (**G2**). **Test:** the demo topic goes to a compiled PDF under $0.50.

If a module is not ready, keep its fake so the run still reaches the PDF.

## [ ] A8: Reproduction table (Ahmad, Sun Dec 20)

**Needs:** A3 finished.

- [ ] 1. GSM8K table: vote, debate, the paper's numbers. **Test:** the table is in `results/`.
- [ ] 2. Start CommonsenseQA, 300 questions. **Test:** the output file grows.

## [ ] C5: Google tools (Cyrine, Mon Dec 21)

`tools/google.py`. **Needs:** D. Never commit `token.json` or the client file.

- [ ] 1. Google Cloud project, 3 APIs, OAuth testing mode with both of you, desktop client. **Test:** login works and creates `token.json`.
- [ ] 2. `drive_upload(folder, files)`. **Test:** `Research Council/<run_id>` appears in Drive.
- [ ] 3. `sheets_append(rows)`. **Test:** a Sheet with the rows.
- [ ] 4. `gmail_send(to, subject, body, attachments)`. **Test:** an email to yourself with an attachment.

## End of week check

- [ ] G2 passed
- [ ] GSM8K reproduction table done
- [ ] Google tools work on their own
