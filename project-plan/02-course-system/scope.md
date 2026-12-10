# Scope

Everything in the middle column is built by **G3, Wed Dec 30**. The right column waits until after the presentation.

| Part | Built by Dec 30 | Waits |
| --- | --- | --- |
| Supervisors | GPT, Gemini, Claude, each with structured output (Pydantic) | A fourth "devil's advocate" role |
| Paper search | arXiv + Semantic Scholar through one MCP server; about 30 candidates with year, citations, references; about 10 picked to cover the whole period | OpenAlex, full citation-graph linker |
| RAG | PyMuPDF text, chunks, bge-small embeddings, Chroma, `retrieve()` | Reranker, hybrid search |
| Claim cards | One fact + exact quote + chunk id + year; code quote check; SQLite store; contradiction pairs go to debate first; "builds on" link cards (quoted, 3/3) | Card merging across many papers |
| Consensus | Blind vote, up to 3 debate rounds, 3/3 = approved, else disputed or dropped | Weighted votes, judge mode |
| Conclusions | 2 to 4 conclusions and the development phases, each tied to approved cards, same 3/3 rule | Multi-level conclusions |
| Writer | `main.tex` + auto `references.bib`; "Development over time" section; table sorted by year; evidence appendix; `% cards:` comments; Tectonic; 3-way sign-off with one fix round | arXiv template polish |
| Diagrams | `request_diagram` (timeline, taxonomy): GPT Mermaid, code render and label check, Gemini meaning check, max 2 retries | More than 2 figures |
| Google tools | Drive folder per run, Sheets paper matrix, 3 Gmail messages | Approval by email reply (dashboard button instead) |
| Dashboard | Live state, votes per card, debate text, cost counter, "Approve plan", Drive link, replay | Run history page |
| Guardrails | Quote check, cost cap, max papers and PDF size, keys only in `.env`, prompt-injection rule, tests | Full red-team test set |
| Evaluation | 5 topics: quote pass rate, approved / disputed / dropped, rounds to agree, cost, time, hand-checked card precision | Single-model baseline comparison |

## Not doing

- Publishing any output anywhere. It is a demo and study tool (arXiv also no longer accepts unreviewed review papers in CS).
- New features after G3 (Dec 30), only fixes.
