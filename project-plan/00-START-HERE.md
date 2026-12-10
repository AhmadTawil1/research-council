# Start here

Course 62024, Architecting Autonomous AI Agents. Team: Ahmad and Cyrine. Presentation: **Thursday Jan 21, 2027**.

## The project in 4 lines

1. **The course system ("Research Council").** Three AI supervisors (GPT, Gemini, Claude) find papers on a topic, turn them into small checked facts ("claim cards"), and must all agree on every fact and conclusion before Claude writes a literature review in LaTeX. Results go to Google Drive, Sheets and Gmail. **This is what gets graded, so it comes first.**
2. **The research.** Reproduce the paper "Debate or Vote" (NeurIPS 2025), then test what happens when agents hold different or false evidence, and whether checking quotes helps. Runs on Colab in the background. Goal: a paper for TMLR after the course.
3. Both parts share one engine: evidence with an exact quote, a code check of the quote, a blind vote, then a short debate.
4. Rule: when time is short, the course system wins. A research step slips first.

## Who works when

| Person | Days (every week) | Session length |
| --- | --- | --- |
| Ahmad | Tue, Wed, Thu, Fri, Sun | 2 hours |
| Cyrine | Wed, Fri, Mon | 2 hours |

Wednesday and Friday are the days you both work, so every joint step happens on one of them.

## The 6 gates

| Gate | Date | Passes when |
| --- | --- | --- |
| G1 | Wed Dec 9 | Design agreed; repo skeleton with stub functions; `pytest` passes |
| G2 | Fri Dec 18 | First full run: topic to compiled PDF on real papers |
| G3 | Wed Dec 30 | Course system feature-complete (only fixes after this) |
| G4 | Fri Jan 8 | Course evaluation and research numbers frozen |
| G5 | Fri Jan 15 | First timed rehearsal |
| G6 | Wed Jan 20 | Final rehearsal; presentation the next day |

## Which file to open

| I want to know... | Open |
| --- | --- |
| What to do in today's session | `01-schedule/week-N.md` (the week you are in) |
| The whole calendar | `01-schedule/weeks-and-gates.md` |
| How the course system works, step by step | `02-course-system/how-a-run-works.md` |
| Which file/component does what, and who owns it | `02-course-system/architecture.md` |
| The exact data shapes (ClaimCard, Vote, ...) | `02-course-system/schemas.md` |
| What the final review paper looks like | `02-course-system/final-output.md` |
| What is in scope and what waits | `02-course-system/scope.md` |
| The research question and design | `03-research/question-and-design.md` |
| Research runs, metrics and checks | `03-research/runs-and-metrics.md` |
| Papers we must cite | `03-research/related-work.md` |
| Tomorrow's design meeting | `04-meetings/dec-9-system-design.md` |
| The demo and who presents what | `05-demo-and-presentation/` |
| How a session runs, budget, keys, risks | `06-rules/` |
| How course topics are covered | `02-course-system/course-topics.md` |

## How to use these files with Claude Code

`CLAUDE.md` in the project root tells Claude Code what the project is, where these files are, and the rules (schemas are a contract, owners, quote rules, keys, cost cap, `AI_USE.md`). Claude Code reads it automatically at the start of every session, so you only need to say:

> Build ticket A4.

Claude Code then finds the ticket in `project-plan/01-schedule/`, reads the schemas, builds it, and runs the check.

When the GitHub repo exists, put `CLAUDE.md` and this `project-plan/` folder in the repo root.
