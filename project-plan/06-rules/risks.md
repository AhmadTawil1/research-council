# Risks and fallbacks

| Risk | What happens | Fallback |
| --- | --- | --- |
| Supervisors agree too easily or never agree | Gates useless or runs stall | Tune the strict prompt on the 20-card set (A9); keep the code rule "accept needs a checked quote" |
| G2 first full run fails on Dec 18 | Week 3 builds on a broken base | Stubs stay for any module not ready; the run still reaches PDF; swap the module in next session |
| An API fails during the live demo | Demo stops | Replay file (A26) and backup video (C15) |
| Google OAuth setup takes long | C5 runs over | Test with your own accounts as test users; Drive first, then Sheets, then Gmail |
| Colab disconnects | Research runs lost | Runner saves each question and resumes |
| Research runs take longer than planned | G4 at risk | Drop seed 3 first, then CommonsenseQA; never touch the course system |
| PDF text is messy (two columns, formulas) | Quotes fail the check | Normalise spaces and hyphens; skip chunks under 200 characters; fall back to the abstract |
| LaTeX does not compile | No PDF | 2 retries, then a simpler template |
| Lecturer requires another framework (Microsoft Agent Framework, AutoGen or CrewAI) | Framework change | Only the orchestrator changes; everything else is framework-free |

## Cut order when a session runs out of time

1. Anything in the "Waits" column of `02-course-system/scope.md`
2. Contradiction pairs (C7)
3. Diagram tool (A12)
4. Research seeds (keep seed 1)

**Never cut:** quote check, consensus, writer, Google tools, the evaluation.
