# Week 1, Dec 8 to 14: foundations

Goal: the engine, paper search and RAG each work on their own. Do the tasks from top to bottom.

## [x] P1: Accounts and keys (Ahmad, Tue Dec 8)

**Needs:** nothing.

- [x] 1. Read `00-START-HERE.md` and `02-course-system/`. **Test:** you can explain the 10 states of a run.
- [x] 2. Create the private GitHub repo and invite Cyrine. **Test:** Cyrine accepted.
- [x] 3. Create the OpenAI, Gemini and Anthropic keys, each with a spending limit. **Test:** each console shows the key and its limit.
- [x] 4. Pick 2 candidate demo topics. **Test:** both written down.

## [ ] D: Repo structure (Both, Wed Dec 9)

**Needs:** P1.

- [x] 1. Folders, placeholder modules and project config. **Test:** `uv run pytest` passes.
- [ ] 2. Push to `main`. **Test:** the files are on GitHub.
- [ ] 3. Both clone. **Test:** `uv sync` and `uv run pytest` pass on both laptops (**G1**).

## [ ] A1: One function to call any model (Ahmad, Thu Dec 10)

`core/llm.py`. **Needs:** D, P1 keys. **Agree first:** the `ask()` signature.

- [ ] 1. Gemini returns structured output. **Test:** "2+2" comes back as a valid Pydantic object.
- [ ] 2. Add OpenAI and Anthropic. **Test:** the same call works for all 3.
- [ ] 3. Add 2 retries on a bad answer. **Test:** a fake provider that fails twice, then answers, succeeds; three failures give a clear error.
- [ ] 4. Cost line per call in `runs/cost.jsonl`. **Test:** 3 calls give 3 lines.
- [ ] 5. Stop at `MAX_RUN_USD` (agree how `ask()` knows which run it is in). **Test:** `MAX_RUN_USD=0` stops the call with a clear error.
- [ ] 6. Add the vLLM provider. **Test:** a fake local server answers (the real one is tried in A14).

## [ ] A2: Voting engine (Ahmad, Fri Dec 11)

`core/log.py`, `core/consensus.py`. **Needs:** A1.
**Agree first, together (15 minutes):** `RunEvent`, `Evidence`, `Vote`, the card fields the vote needs, and how the quote check is called and finds its chunk.

- [ ] 1. `log.py` writes one `RunEvent` per line to `runs/<run_id>/events.jsonl`. **Test:** 2 events give 2 readable lines.
- [ ] 2. Blind round 1. **Test:** with fake agents, no voter sees another vote; 3 accepts give approved.
- [ ] 3. Up to 3 debate rounds. **Test:** 2 to 1 for 3 rounds gives disputed.
- [ ] 4. Quote rule, with a fake quote checker for now (the real one comes in C3). **Test:** a bad quote gives dropped; an accept without a quote counts as reject.
- [ ] 5. One event per vote. **Test:** event count equals vote count.

## [ ] C1: Paper search (Cyrine, Fri Dec 11)

`tools/search_mcp.py`. **Needs:** D. **Agree first:** `Paper`, `search()`, `pick_over_time()`.

- [ ] 1. `search_arxiv(query, n)`. **Test:** "multi-agent debate" returns papers with title, authors, year and PDF link.
- [ ] 2. `search_semantic_scholar(query, n)` with year, citations and references. **Test:** those fields are filled.
- [ ] 3. Merge duplicates by arXiv id or DOI (a paper's date is its first arXiv version). **Test:** about 30 candidates, no duplicates.
- [ ] 4. `pick_over_time(candidates, k=10)`: 2 to 3 foundational papers, the main follow-ups, the newest. **Test:** the 10 span at least 3 years and include the most-cited older paper.
- [ ] 5. `get_pdf(paper_id)` and all tools served through MCP. **Test:** a test client calls each tool.

## [ ] A3: Start the reproduction run (Ahmad, Sun Dec 13)

Colab. **Needs:** nothing from the repo.

- [ ] 1. Clone `deeplearning-wisc/debate-or-vote` and load Qwen2.5-7B-Instruct. **Test:** one question gets an answer.
- [ ] 2. Run 20 GSM8K questions, 5 agents, 5 rounds, saving after each. **Test:** vote and last-round accuracy are printed.
- [ ] 3. Launch all 300. **Test:** the output file grows.

## [ ] C2: Search index (Cyrine, Mon Dec 14)

`council/rag.py`. **Needs:** C1. **Agree first:** `Chunk`, `index()`, `retrieve()`.

- [ ] 1. Download PDFs and extract text with PyMuPDF. **Test:** the text of one paper is readable.
- [ ] 2. Cut into chunks of about 800 characters with overlap, `chunk_id = paper_id#n`. **Test:** each id maps back to the right page text.
- [ ] 3. bge-small embeddings into Chroma. **Test:** 10 papers indexed in under 4 minutes.
- [ ] 4. `retrieve(query, k)`. **Test:** "voting versus debate" returns 3 relevant chunks with ids.

## End of week check

- [ ] G1 passed
- [ ] `ask()`, `run_consensus()`, search and RAG each pass their own tests
- [ ] GSM8K reproduction is running on Colab
