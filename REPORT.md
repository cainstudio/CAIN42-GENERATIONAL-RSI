# The 15 questions, answered so far

**Interim, 17 December 2026.** These answers cover CIE-1 only (commit `9c32558`): made-up puzzles, 48 lineages per condition, eight generations. Points are percentage points of tasks solved, with 95% intervals. Planned tests (T numbers) are in [its results](https://github.com/cainstudio/cain42-cie-1-inheritance-study/blob/9c325586505c6f3e0a73f303c389846ba9795660/results/TESTS.txt). The rest was calculated here after the results were known, without correction for the number of comparisons.

| Question | Answer |
|---|---|
| 1. Did each generation beat its parent? | **No.** In the stable world 4 of 7 did (1, 2, 4 and 7) and 3 showed no clear change |
| 2. Did each inherit useful improvements? | **Yes, in a stable world:** +12.9 [+11.6, +14.3] over inheriting nothing (T1, generations 1 to 7 together) |
| 3. Did they survive unfamiliar tasks? | **Partly.** Each generation met new tasks, and the method also worked in a puzzle type never used in development (T4, +14.8). Nothing was carried from one type to another |
| 4. Did successors solve more? | **Yes, in a stable world:** +17.3 [+15.4, +19.2] from generation 0 to 7 |
| 5. Did successors become better improvers? | **Not measured** |
| 6. Did the next generation make more valuable improvements? | **Not measured.** New inventions per generation fell from 1.7 to 0.3 |
| 7. Did improvement get more efficient? | **No sign of it.** Solving took less work per task (10,648 down to 9,687 steps), but gains per generation shrank |
| 8. Did gains survive equal compute? | **Yes, in a stable world:** +18.9 [+17.4, +20.4] over never learning at equal total work (T3) |
| 9. Was improvement cumulative? | **Yes, for solving, in a stable world.** The gain from inheriting was still rising after generation 2 (T10, +1.35 a generation) |
| 10. Was there acceleration? | **No.** Steps 5 to 7 were 2.8 [2.3, 3.4] points smaller than steps 1 to 3 |
| 11. Did any generation regress? | **Yes.** Generations 3 and 5 when one rule changed each time, and generation 1 when all did |
| 12. What helped most? | Inheriting finished inventions alone gave +10.0 (T6), in a separate comparison |
| 13. What failed? | Inheriting trust in the learning methods (T9); learning when tasks share nothing (T11); inheriting to find something brand new (T12, -7.4) |
| 14. What blocked generalisation? | Probably old inventions still taking up search after the rules changed (not tested separately). Inheritance stopped paying back from generation 5 with one change a generation, and at once when everything changed |
| 15. What should come next? | Test axis B: let a parent's improver and a child's improver work on the same start with equal compute. IMPROVER-1 was the first: the child was better, but improving itself was not the reason. Next: short checked rounds as an idea of their own, and a stronger starting improver |

See also [learning cost](LEARNING_COST.md) and [all hypotheses](experiments.json).
