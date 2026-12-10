# Demo script

One run takes about 10 minutes; it is shown in about 5 with the slow parts narrated. If the network or an API fails, use the replay file (A26) or the backup video (C15).

## Steps

1. Type the topic in the dashboard. The plan appears and the plan email arrives; press "Approve plan".
2. Search: papers appear from arXiv and Semantic Scholar through the MCP server, spread over the years of the field; the paper matrix fills in Google Sheets.
3. Index and cards: chunks go into Chroma; claim cards appear with their quotes; bad quotes turn red.
4. Fact gate: three dots per card fill in as GPT, Gemini and Claude vote; one disputed card shows its debate rounds.
5. Conclusions gate: conclusions and the development phases, each linked to its cards, accepted 3/3.
6. Writing: Claude writes the LaTeX and asks for the timeline diagram; the figure is checked and inserted.
7. Sign-off and publish: the PDF, `.tex` zip and audit log land in Drive; the final email arrives.
8. One slide with the research result: vote vs debate vs debate + check under Misleading evidence.

## Demo checks (definition of done at G3, Dec 30)

- [ ] 2 full runs in a row, each under 15 minutes
- [ ] Each run costs under $0.50
- [ ] Every accepted fact has a quote that passes the check
- [ ] The PDF compiles, with the timeline figure and the evidence appendix
- [ ] Drive, Sheets and all 3 emails work
- [ ] The dashboard shows every state; replay works
