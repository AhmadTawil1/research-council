# Research: runs and metrics

## Runs

| Step | Size | Runs | Where | Tickets |
| --- | --- | --- | --- | --- |
| Reproduction | GSM8K and CommonsenseQA, 300 questions each, 5 agents, 5 rounds | 2 | Colab, original repo | A3, A8, A18 |
| Main grid | HotpotQA distractor, 300 questions, 5 agents, 3 rounds | 3 setups x 2 methods (debate, debate + check) x 3 seeds = 18; vote = round 0 | Colab, our engine | A13, A14, A16 |
| Scoring | See metrics below | - | Laptop | A17, A19, A20, A23 |
| Data audit | 30 Misleading + 30 Split examples by hand | - | Sheet | C13 |

Estimated 15 to 30 Colab GPU hours with vLLM. The runner saves after every question and resumes after a disconnect.

## Metrics

- **Accuracy:** exact match and F1 (SQuAD normalisation), per round
- **Gap closed:** in Split, how much of the distance between Split-Vote and Shared-Vote a method recovers
- **Flips:** right to wrong and wrong to right, per round
- **Misinformation spread:** in Misleading, how many agents end on the false answer, and how often it becomes the final answer
- **Quote validity:** share of quotes that pass the check
- **Disclosure rate:** how often an agent quotes its own gold paragraph
- **Cost:** model calls and tokens per question

**Statistics:** paired bootstrap (10,000 samples), McNemar on the same questions, Holm correction across hypotheses, 3 seeds.

## Checks on the results

- Reproduction: debate is no better than vote by more than a few points, as the paper reports. If far off, write down why (smaller sample, newer library versions) instead of rerunning.
- Shared: vote and debate are close. This is the sanity check that our engine behaves like theirs.
- Misleading: how often agent 5's false fact ends up in the final answer, with and without quote checks. **Headline number for the presentation.**

## Frozen numbers

All final numbers go in `results/FROZEN.md` at G4 (Jan 8), updated once after the data audit (A23, Jan 12). Slides use only this file.

## After the presentation (for the paper)

Finish the draft (A22, A25), add a second dataset (2WikiMultiHopQA) or a second model if reviewers would expect it, related work. Target: TMLR, around February 2027.
