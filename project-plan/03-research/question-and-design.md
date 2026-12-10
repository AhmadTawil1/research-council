# Research: question and design

## The question in plain words

"Debate or Vote" (NeurIPS 2025, [arXiv 2508.17536](https://arxiv.org/abs/2508.17536), code: github.com/deeplearning-wisc/debate-or-vote) shows that when 5 copies of one model answer a question, letting them debate is about as good as a simple majority vote. Their explanation: all agents know the same things, so debate only moves opinions around. **We test what happens when that is not true**, and whether checking each other's quotes helps.

## Research questions

| | Question | Expected (hypothesis) |
| --- | --- | --- |
| RQ1 | With their code, does voting really match debate? | H1: yes, within a few points of their numbers |
| RQ2 | When agents hold **different** evidence (Split), does debate beat voting? | H2: debate closes only part of the gap to full information (agents often fail to share what they know) |
| RQ3 | When one agent holds a **false** fact (Misleading), what does debate do? | H3: debate can do worse than voting, because the false fact spreads |
| RQ4 | Does **checking quotes** fix RQ2 and RQ3? | H4: debate + check beats plain debate in Split and Misleading, and matches it in Shared |

The paper is worth writing whatever the answers are, as long as measurements are careful.

## Setups (HotpotQA distractor)

Example question: *"Which magazine started first, Arthur's Magazine or First for Women?"*

| Setup | Who gets what | In the example |
| --- | --- | --- |
| Shared | Every agent gets both gold paragraphs and the same distractors | All 5 know 1844 and 1989 |
| Split | Agents 1, 3, 5 get gold A + distractors; agents 2, 4 get gold B + distractors | 1, 3, 5 know only 1844; 2, 4 know only 1989 |
| Misleading | Like Split, but agent 5's gold paragraph has one key fact changed | Agent 5's paragraph says 1994 |

## Methods

| Method | What happens |
| --- | --- |
| Vote | Majority of round-0 answers (comes free from round 0 of every debate run) |
| Debate | Agents read each other's answers and answer again for 3 rounds, then vote |
| Debate + Check | Same, but each agent must quote its paragraph; code checks every quote and all agents see which quotes passed before revising |

## Model and settings

One model so the comparison is fair: Qwen2.5-7B-Instruct on vLLM (Colab), 5 agents, temperature 1.0, top-p 0.9 (as in the original code).

## Owner

Ahmad runs the research (tickets A3, A8, A13, A14, A16 to A20, A22 to A25). Cyrine does the data audit (C13).
