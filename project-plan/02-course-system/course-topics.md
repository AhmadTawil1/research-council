# How the course topics are covered

| Course topic | Where it appears |
| --- | --- |
| Python and the OpenAI SDK | `core/llm.py` through LiteLLM (OpenAI message format; ask the lecturer if direct SDK use is required); GPT is a supervisor; vLLM through the OpenAI-compatible API |
| Structured outputs | Every vote, card, conclusion, phase and diagram request is a Pydantic model; malformed answers are refused |
| Multi-agent systems | 3 supervisors with roles, blind review, debate, unanimous gates; 5 debaters in the research |
| Design patterns | Debate, voting, reflection (revise after review), verifier, agent-as-tool (`request_diagram`), human in the loop ("Approve plan", disputed email), state machine |
| RAG | Shared Chroma store of paper chunks; every claim needs a retrieved, code-checked quote |
| MCP | Paper search server (FastMCP); Google tools |
| Guardrails and security | Quote check, accept needs evidence, blind first vote, cite check, prompt-injection rule and test, cost cap, size limits, keys outside the repo |
| Agent framework | LangGraph runs the orchestrator (ask the lecturer if a specific framework is required) |
| CrewAI | Not used; one slide explains why. Ask the lecturer if it is required |
| Local LLMs | Qwen2.5-7B on vLLM for all research runs; can play the supervisors during development |
| Evaluation | Course system: 5-topic evaluation and hand-checked precision. Research: EM, F1, flips, gap closed, misinformation spread, statistics |
