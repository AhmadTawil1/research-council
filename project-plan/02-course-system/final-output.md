# The final output

The output is a normal review paper written by Claude in its own words, not a list of quotes. It is 6 to 10 pages for 10 papers, LaTeX compiled to PDF. The approved claim cards are the evidence under it: every factual sentence must come from approved cards and cite their papers. It is for study and the demo only and is never published.

## What the PDF contains

1. Title and abstract
2. Introduction: topic, sub-questions, how sources were found (query, arXiv and Semantic Scholar, number of papers, years covered)
3. **Development over time:** the field's story in date order, built from the approved phases and "builds on" links
4. Thematic sections: one per sub-question, synthesising approved facts across papers ("two papers find X, a third finds Y under Z")
5. Comparison table sorted by year: paper, year, method, dataset, main result
6. **Timeline figure:** papers by year with "builds on" arrows (from `request_diagram`)
7. Conclusions: only the 2 to 4 conclusions all three supervisors accepted
8. Open questions: disputed cards, both sides with their quotes, marked as not agreed
9. References: auto-built `references.bib`
10. **Appendix, evidence table:** card id, fact, exact quote, paper. A reader can trace any sentence to its source

## How one paragraph looks (made-up example)

```latex
Early work proposed letting several model copies debate to improve
reasoning \cite{paperA}. Later studies found that most of this gain comes
from majority voting rather than the discussion itself \cite{paperB, paperC}.
% cards: c3, c12, c17
```

The hidden `% cards:` line is what sign-off uses: each supervisor checks the paragraph says nothing beyond those cards.

## Everything the user gets

| Output | Where |
| --- | --- |
| `review.pdf` | Drive |
| `review_latex.zip` (`main.tex`, `references.bib`, `figures/`; opens in Overleaf) | Drive |
| `audit_log` (`events.jsonl`: every card, vote, quote, debate) | Drive |
| Paper matrix: title, year, venue, link, chunks, verified 3/3 | Google Sheets |
| Email 1: the plan (topic, sub-questions, number of sources) | Gmail |
| Email 2: disputed points with both sides' quotes | Gmail |
| Email 3: final summary + Drive link | Gmail |
