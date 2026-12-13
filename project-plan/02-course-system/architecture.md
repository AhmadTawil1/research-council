# Architecture

One Python repo. The course system and the research share the `core/` engine. The orchestrator runs on LangGraph; if that blocks you, a plain Python state machine with the same states is the fallback. LangGraph only orders the states: model calls still go through `ask()`.

## Repo layout and owners

```
core/
  schemas.py        data shapes (see schemas.md)                 Both
  llm.py            ask() for OpenAI, Gemini, Anthropic, vLLM    Ahmad  (A1)
  consensus.py      blind vote, debate rounds, status rules      Ahmad  (A2)
  quotecheck.py     word-for-word quote check                    Cyrine (C3)
  log.py            RunEvent -> events.jsonl                      Ahmad  (D)
tools/
  search_mcp.py     MCP server: arXiv, Semantic Scholar, PDFs    Cyrine (C1)
  google.py         Drive, Sheets, Gmail                          Cyrine (C5, C6)
council/
  orchestrator.py   the 10 states                                 Ahmad  (A4, A7)
  rag.py            PDF text, chunks, Chroma, retrieve()          Cyrine (C2)
  cards.py          extract_cards(), card store (SQLite)          Cyrine (C4)
  links.py          contradiction pairs, "builds on" links       Cyrine (C7)
  conclusions.py    conclusions and phases                        Ahmad  (A5)
  writer.py         main.tex, references.bib, Tectonic            Ahmad  (A6)
  signoff.py        paragraph vs cards check                      Ahmad  (A9)
  diagrams.py       request_diagram, Mermaid, checks              Ahmad  (A12)
  guardrails.py     limits and injection rule tests               Cyrine (C8)
app/
  dashboard.py      Streamlit live view and replay                Ahmad  (A10, A11)
eval/
  council_eval.py   course system evaluation                      Cyrine (C9, C10)
research/
  third_party/debate-or-vote/   original code, untouched          Ahmad  (A3)
  hotpot.py         Shared / Split / Misleading setups            Ahmad  (A13)
  runner.py         debate runs on vLLM                           Ahmad  (A14)
  score.py          metrics and statistics                        Ahmad  (A17)
results/            tables, FROZEN.md
tests/              each owner tests their own code
project-plan/       these plan files
CLAUDE.md           rules Claude Code reads every session          Both
AI_USE.md           AI use disclosure                              Both
```

## How the pieces call each other

```
dashboard  <-- reads events.jsonl
    |
orchestrator --> llm.ask() (GPT, Gemini, Claude)
    |  PLAN ------------> google.gmail_send (plan email)
    |  SEARCH ----------> search_mcp (arXiv, Semantic Scholar) -> pick_over_time
    |  INDEX -----------> rag.index() -> Chroma; google.sheets_append (paper matrix)
    |  CARDS -----------> rag.retrieve() -> cards.extract_cards() -> quotecheck; links
    |  FACT GATE -------> consensus.run_consensus(card)
    |  CONCLUSIONS -----> conclusions.propose() -> consensus.run_consensus()
    |  WRITE -----------> writer (Claude) -> diagrams.request_diagram (GPT, Gemini) -> Tectonic
    |  SIGN-OFF --------> signoff (3 supervisors)
    |  PUBLISH ---------> google.drive_upload, gmail_send (disputed + final)
```

Every state writes one line to `runs/<run_id>/events.jsonl`. The dashboard, the evaluation script and replay mode read only this file.

## Stack

| Layer | Choice |
| --- | --- |
| Language | Python 3.10+, `uv` for packages, pinned versions |
| Models (course) | OpenAI small model, Gemini Flash (free tier), Anthropic small model; all called through LiteLLM (pinned version) |
| Models (research) | Qwen2.5-7B-Instruct on vLLM in Colab (L4 or A100) |
| Framework | LangGraph for the orchestrator (pinned version, added at A4) |
| Structured outputs | Pydantic v2 |
| RAG | Chroma, `BAAI/bge-small-en-v1.5`, PyMuPDF |
| Tools | MCP Python SDK (FastMCP) |
| Papers | arXiv API, Semantic Scholar API (free) |
| Google | Drive, Sheets, Gmail APIs with OAuth (testing mode) |
| Diagrams | Mermaid + mermaid-cli (`mmdc`) |
| LaTeX | Tectonic |
| Screen | Streamlit |
| Stats | numpy, scipy, statsmodels |
