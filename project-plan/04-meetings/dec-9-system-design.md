# Zoom system design session, Wed Dec 9 (2 hours)

The meeting ends with a repo you can both build in on Friday: `core/schemas.py` (matching `02-course-system/schemas.md`), and stub functions that return fake data. Nobody changes an agreed name or field alone later.

## Before the meeting

- Both: read `00-START-HERE.md` and `02-course-system/how-a-run-works.md`
- Ahmad: repo created, Cyrine invited, 3 API keys working (ticket P1)

## Agenda

| Time | Topic | Decide or produce |
| --- | --- | --- |
| 0:00 to 0:10 | The demo story | Walk the demo from "user types a topic" to "email arrives with the PDF". Pick the demo topic |
| 0:10 to 0:40 | States and data flow | Draw the 10 states (`02-course-system/how-a-run-works.md`). For each: input, output, owner |
| 0:40 to 1:10 | Interfaces | Go through `02-course-system/schemas.md` field by field: keep, change or add. Agree the function signatures at the end of that file |
| 1:10 to 1:20 | Tickets and done | Read week 1 and week 2 together; agree the demo checks in `05-demo-and-presentation/demo-script.md` |
| 1:20 to 2:00 | Build the skeleton live | One of you shares the screen while Claude Code writes the repo layout (`02-course-system/architecture.md`), `core/schemas.py`, `core/log.py` and one stub per function (right signature, fake return value). Copy `CLAUDE.md` and `project-plan/` into the repo root and fill in the Commands section of `CLAUDE.md`. Commit and push |

## Outputs (check before hanging up)

- [ ] Demo topic chosen
- [ ] `core/schemas.py`, `CLAUDE.md` and `project-plan/` on `main`; any schema change also written into `02-course-system/schemas.md`
- [ ] Every function from the signatures list exists as a stub
- [ ] Both of you cloned the repo and `pytest` passes (**G1**)
- [ ] Open questions listed (for example: does the lecturer require CrewAI or AutoGen?)

## Notes

(write decisions here during the meeting)

**Candidate demo topics** (picked Dec 10, final choice to be agreed with Cyrine):

1. "Does multi-agent debate improve LLM reasoning?" (main)
2. "Can LLMs reason with fewer tokens without losing accuracy?" (efficiency)
