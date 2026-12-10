# Schemas (data shapes)

**Draft only.** Each shape and signature is agreed when its step is built; `core/schemas.py` holds the agreed ones. The text below is a starting point.

These go in `core/schemas.py` on Dec 9. They are the agreement between Ahmad and Cyrine: as long as both sides use them, each can build and test alone with fake data. Change them only together.

## Shared

```python
from typing import Literal, Optional
from pydantic import BaseModel, Field

Verdict = Literal["accept", "revise", "reject"]

class Evidence(BaseModel):
    chunk_id: str            # e.g. "paperB#4"
    quote: str               # must appear word for word in the chunk

class Vote(BaseModel):
    voter: Literal["gpt", "gemini", "claude"] | str   # "agent_1".. in research
    verdict: Verdict
    evidence: Optional[Evidence] = None   # required for accept (code rule)
    reason: str = Field(max_length=400)
    round: int               # 1 = blind

class QuoteCheck(BaseModel):  # made by code, never by a model
    chunk_id: str
    found: bool
    reason: str = ""

class RunEvent(BaseModel):    # one line in events.jsonl
    ts: str
    run_id: str
    state: str
    event: str               # "enter", "vote", "status", "cost", ...
    data: dict = {}
```

## Course system

```python
class Paper(BaseModel):
    paper_id: str            # e.g. "paperB"
    title: str
    authors: list[str]
    year: int                # first arXiv version
    venue: Optional[str]
    citation_count: int = 0
    references: list[str] = []   # paper_ids it cites, when known
    source: Literal["arxiv", "semantic_scholar"]
    pdf_url: Optional[str]
    bibtex: str

class Chunk(BaseModel):
    chunk_id: str            # "<paper_id>#<n>"
    paper_id: str
    page: int
    text: str

class ClaimCard(BaseModel):
    card_id: str             # "c12"
    paper_id: str
    year: int
    kind: Literal["problem", "method", "dataset", "result",
                  "limitation", "builds_on", "contradiction"]
    claim: str               # one sentence
    evidence: Evidence
    related_paper_id: Optional[str] = None   # for builds_on / contradiction
    proposed_by: str
    votes: list[Vote] = []
    status: Literal["proposed", "in_review", "approved",
                    "disputed", "dropped"] = "proposed"

class Conclusion(BaseModel):
    conclusion_id: str
    text: str
    card_ids: list[str]      # approved cards only
    votes: list[Vote] = []
    status: Literal["proposed", "approved", "disputed"] = "proposed"

class Phase(BaseModel):      # development over time
    period: str              # e.g. "2023" or "2024-2025"
    what_changed: str
    card_ids: list[str]
    status: Literal["proposed", "approved", "disputed"] = "proposed"

class DiagramRequest(BaseModel):
    kind: Literal["timeline", "taxonomy"]
    card_ids: list[str]
    description: str

class ReviewRun(BaseModel):
    run_id: str
    topic: str
    state: str
    papers: list[Paper] = []
    cards: list[ClaimCard] = []
    conclusions: list[Conclusion] = []
    phases: list[Phase] = []
    cost_usd: float = 0.0    # stops at MAX_RUN_USD
```

## Research

```python
class AgentAnswer(BaseModel):
    agent_id: int            # 1..5
    round: int               # 0 = first answer (vote)
    answer: str
    citations: list[Evidence] = []
    rationale: str
    parse_ok: bool

class RunConfig(BaseModel):
    run_id: str
    model: str = "Qwen/Qwen2.5-7B-Instruct"
    setup: Literal["shared", "split", "misleading"]
    method: Literal["debate", "debate_check"]   # vote = round 0
    rounds: int = 3
    seed: int = 0
    temperature: float = 1.0
    top_p: float = 0.9
```

## Function signatures (stubs on Dec 9)

```python
def ask(provider: str, messages: list[dict], schema: type[BaseModel]) -> BaseModel: ...
def search(query: str, n: int = 30) -> list[Paper]: ...
def pick_over_time(candidates: list[Paper], k: int = 10) -> list[Paper]: ...
def index(papers: list[Paper]) -> int: ...                       # returns chunk count
def retrieve(query: str, k: int = 5) -> list[Chunk]: ...
def extract_cards(question: str, chunks: list[Chunk], provider: str) -> list[ClaimCard]: ...
def quote_check(card: ClaimCard) -> QuoteCheck: ...
def find_links(cards: list[ClaimCard], papers: list[Paper]) -> list[ClaimCard]: ...
def run_consensus(item, supervisors: list[str], max_rounds: int = 3) -> str: ...  # final status
def write_paper(run: ReviewRun) -> str: ...                       # path to main.tex
def request_diagram(req: DiagramRequest) -> Optional[str]: ...    # path to figure or None
def publish(run: ReviewRun, files: list[str]) -> str: ...         # Drive folder link
```
