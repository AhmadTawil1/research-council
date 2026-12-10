# How a session runs (2 hours)

1. **10 minutes:** pull `main`; read your ticket in `01-schedule/week-N.md` and `02-course-system/schemas.md`.
2. **90 minutes:** give Claude Code the ticket text, the schemas file and the check. Build, run the check, fix.
3. **20 minutes:** open a pull request; merge it yourself if the check passes (the other person reads it before their next session); add one line to `AI_USE.md` (what Claude Code wrote, what you changed).

## Rules

- Nobody changes a schema or function signature without telling the other person first.
- One ticket = one branch = one pull request.
- Each person writes tests for their own code.
- A ticket not done in its session follows the cut order in `risks.md`; the gates do not move.
- Wednesdays and Fridays: 5-minute sync at the start (what's done, what's blocked).
