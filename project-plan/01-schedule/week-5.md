# Week 5, Jan 5 to 11: results

Goal: all numbers frozen on Friday Jan 8 (**G4**), plus the README and the research data audit. Do the tasks from top to bottom.

## [ ] A18: Reproduction table (Ahmad, Tue Jan 5)

**Needs:** A8, CommonsenseQA run finished.

- [ ] 1. GSM8K and CommonsenseQA, vote versus debate, with CIs, next to the paper's numbers. **Test:** the table is saved; any gap has a one-line reason.

## [ ] A19: HotpotQA table (Ahmad, Wed Jan 6)

**Needs:** A16, A17.

- [ ] 1. 3 setups x 3 methods, 3 seeds, CIs and tests. **Test:** every cell has a mean and a CI.

## [ ] C11: Hand-check cards (Cyrine, Wed Jan 6)

**Needs:** C10.

- [ ] 1. Judge 40 approved and 20 dropped cards: does the quote support the fact? **Test:** 60 judgements in a sheet and a precision number.

## [ ] A20: Figures (Ahmad, Thu Jan 7)

**Needs:** A19.

- [ ] 1. Accuracy by setup x method. **Test:** readable from the back of a room.
- [ ] 2. Misinformation spread by round. **Test:** the same.

## [ ] T2: Freeze the numbers (Both, Fri Jan 8, first hour, G4)

**Needs:** A18, A19, C10, C11.

- [ ] 1. Review the numbers and write `results/FROZEN.md`. **Test:** it is on `main`.
- [ ] 2. Agree the slide story. **Test:** written down.

## [ ] C12: README (Cyrine, Fri Jan 8, after T2)

- [ ] 1. Install, keys, how to run, how to replay. **Test:** a fresh clone runs the demo using only the README.

## [ ] A21: Clean up (Ahmad, Fri Jan 8, after T2)

- [ ] 1. Complete `AI_USE.md`, remove dead code. **Test:** `pytest` is green.
- [ ] 2. Secret scan. **Test:** it finds nothing.

## [ ] A22: Paper draft, method and setup (Ahmad, Sun Jan 10)

- [ ] 1. Write both sections in Overleaf. **Test:** both written.

## [ ] C13: Research data audit (Cyrine, Mon Jan 11)

**Needs:** A16.

- [ ] 1. 30 Misleading examples: was the fact really changed? **Test:** sheet filled.
- [ ] 2. 30 Split examples: did the right agent get the right paragraph? **Test:** sheet filled, bad items listed for Ahmad.

## End of week check

- [ ] G4 passed
- [ ] README and `AI_USE.md` done
- [ ] Data audit list sent to Ahmad
