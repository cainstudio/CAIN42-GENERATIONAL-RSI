# CAIN-42 generational RSI: is each generation better at solving, and at improving?

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED**

This is the public record of CAIN-42's generations. Each one is measured on two separate axes, and a higher number is never treated as proof of more intelligence.

| Axis | Finding so far |
|---|---|
| **A. Solving** | Better in a stable world: 13.1% of new puzzles solved in generation 0, 30.4% in generation 7. The same engine inheriting nothing stayed near 13%. **Growth slowed:** later steps were smaller than early ones |
| **B. Improving** | **Better, but not because it improved itself.** In [IMPROVER-1](https://github.com/cainstudio/cain42-improver-1-self-improvement-test) an improver became better at improving solvers: 4.1 to 5.1 more tasks solved per 100, also on new kinds in the same made-up worlds. The original improver did as well when it made the same rounds of edits |
| **When the world changes** | Generations got **worse**: -2.2 points when one hidden rule changed each generation, -5.8 when all of them did |
| **Learning cost** | Learning took about 3% of the work and repaid it in three of four conditions, by 2.0 to 18.9 points. It lost 2.9 points when tasks shared nothing |

**[Open the dashboard](https://cainstudio.github.io/CAIN42-GENERATIONAL-RSI/)** · [Answers to the 15 questions](REPORT.md) · [Learning cost](LEARNING_COST.md) · [How we could be fooled](HOW_WE_COULD_BE_FOOLED.md)

![Lineage graph: eight generations in four conditions, with scores and comparison to the parent](docs/lineage.svg)

## Check it
```
git clone https://github.com/cainstudio/CAIN42-GENERATIONAL-RSI && cd CAIN42-GENERATIONAL-RSI
./verify.sh
```
It needs only Python 3, takes a few minutes and ends with `PASS`. `./verify.sh PATH_TO_CIE1_CLONE` also redoes the numbers from the raw files of [CIE-1](https://github.com/cainstudio/cain42-cie-1-inheritance-study).

`./tamper_test.sh` damages a copy in six ways and expects every one to be caught.

## What is in it
| Content | File |
|---|---|
| 41 generations with parent hash, checkpoint, inheritance, both axes, cost, rival and limits | [registry.jsonl](registry.jsonl) |
| 8 experiments and 39 hypotheses, with the predictions made beforehand | [experiments.json](experiments.json) |
| 1,902 inventions: when made, who inherited them, whether kept or retired | [cie1_inventions.jsonl.gz](data/cie1_inventions.jsonl.gz) |
| All 952 public repositories, with the commit each was at on 17 December 2026 | [inventory.tsv](data/inventory.tsv) |
| Solved tasks, errors and work for every lineage and generation | [cie1.tsv](data/cie1.tsv) |

The first 32 generations are eight in each of four conditions and come from one study, [CIE-1](https://github.com/cainstudio/cain42-cie-1-inheritance-study), with 48 lineages per condition. There a generation inherits finds and inventions; **its program code does not change**. The other nine are an improver and its eight successors from [IMPROVER-1](https://github.com/cainstudio/cain42-improver-1-self-improvement-test), averaged over 24 lineages. There the improver's own steps do change. Its axis A is empty, because an improver solves nothing itself.

The inventory records each repository's position. It does not mean that each one was read or rechecked.

## How a generation earns a label
[genreg.py](genreg.py) works the labels out from recorded measurements, and stores what earned each one. Nobody can type one in. "Passed" means a test planned in public, on fresh seeds, for no more work than the rival.

| Label | Needs | Earned by |
|---|---|---|
| PROPOSED | An entry with parent, costs, evidence and limits | All 41 |
| IMPLEMENTED | Code at a fixed commit | All 41 |
| EXPERIMENTAL | Axis A or B measured | All 41 |
| REPRODUCED | Passed any of the tests below on fresh seeds | Stable world: 1 and 7 |
| RESCORED | Passed, and a second program confirmed the scores of the same run | Improver: 8 |
| TASK-IMPROVEMENT-QUALIFIED | Passed against its rival at solving, itself or through the solvers it makes | Stable world: 1 and 7. Improver: 8 |
| INHERITANCE-QUALIFIED | Passed: what it hands on helps later generations | Stable world: 7 |
| COMPUTE-EFFICIENCY-QUALIFIED | Passed against never learning at equal total work | Stable world: 7 |
| TRANSFER-QUALIFIED | Passed on unfamiliar task families | None. Improver 8 passed on sealed kinds of task, but inside the same family of made-up worlds |
| RSI-IMPROVEMENT-QUALIFIED | Its improver beats the original from the same start, **and** improving itself is shown to be the reason; scored by someone else | None. Improver 8 passed the first half and failed the second |
| META-IMPROVEMENT-QUALIFIED | Its improver is better at improving improvers, scored by someone else | None. Improver 8 narrowly missed: +0.9992 and +1.31 points against a pass mark of 1.0 in both scorings |
| COMPOUNDING-QUALIFIED | Better on both axes three generations in a row | None |
| INDEPENDENTLY-REPLICATED | An outside person repeated it | None |

Generation 7's labels come from tests that cover generations 1 to 7 together, and improver 8's from tests that cover 1 to 8.

The RSI rule became stricter after IMPROVER-1. Under the old wording, improver 8 would have earned the label although its self-improvement made no difference. Every entry from version 0.2.0 is unchanged.

**People outside who checked CAIN-42:** [Darla Brown](https://zenodo.org/records/25246277) signed a reproduction of an older engine, KSR-81R (run output not public yet). [Amanda](https://github.com/cainstudio/cain-42-external-review-ledger) signed a paid offline review of published files. Neither covers these generations.

**Trusted generation: none.** Trust needs approval by a named person who did not make it, and can be rolled back without deleting anything. The tool records the name but cannot prove who typed it.

## The ladder, G0 to G10
These are goals for the whole program, not the CIE-1 generations above.

| Rung | Goal | State |
|---|---|---|
| G0 | Frozen starting point | **Built, not frozen:** the [common core](https://github.com/cainstudio/cain42-common-core). Development tasks only; final test not run |
| G1 | Better at solving | Shown only on made-up puzzles |
| G2 | A better improver | Shown in small made-up worlds in [IMPROVER-1](https://github.com/cainstudio/cain42-improver-1-self-improvement-test). Improving itself was not the reason |
| G3 | Unfamiliar tasks | Not shown between domains. New kinds inside one family of made-up worlds: yes, in IMPROVER-1 |
| G4 | Inheritance | Shown in a stable world. Harm is not yet prevented when the world changes |
| G5 | Combining abilities | One small test: the [whole did not beat its best part](https://github.com/cainstudio/cain42-unified-loop-demo) |
| G6 | Choosing what to pursue | One test: +1.7 points, below its pass mark of 2 |
| G7 | Improving the improvement of improvers | Not shown. Narrow miss in IMPROVER-1 |
| G8 | Repeated transfer | Not started |
| G9 | Research on its own | Not started |
| G10 | Compounding | Not shown. Growth slowed in CIE-1, and later improvers did not clearly add in IMPROVER-1 |

## The machinery
| Part | State |
|---|---|
| Registry, lineage, qualification, experiment and hypothesis register, cost record, rollback record, verifier, dashboard | **Working here**, with 21 software tests |
| Checkpoints | Recorded by commit and hash. The files stay in their own repositories |
| Inheritance engine and solving tests | Working in CIE-1. Joined to this registry by [build.py](build.py), after the fact |
| Engine for outside puzzles | Working in the common core, development only |
| Improver test for each generation | Built, development only, no result |
| Building successors automatically | One development run in the common core, not registered |
| Choosing the next experiment, forming hypotheses | Done by AI agents and people. Not automated here |
| Publishing | Done by hand after the checks pass |

## Add a generation
Call `Registry.load('registry.jsonl').register(...)`, then `save()`. Entries are chained by hash and hold the parent's hash. Either axis may be `"not measured: reason"`. A later test is added with `measure`, and `relabel` works out the labels again. Corrections are new entries.

Anyone can rebuild a whole chain from scratch. To detect that, compare the last hash with the one in the release notes.

## Starting evidence
Before new generations start, the older findings were [checked at their sources](https://github.com/cainstudio/CAIN42-OMEGA-ULTIMATE-RSI-INTELLIGENCE-LOOPS/blob/main/stage0/FRONTIER_CHECK.md). Every number was real, but the often quoted +15.77 points came from a weak rival.

Part of [CAIN-42](https://github.com/cainstudio/CAIN-42-INVESTOR-AND-TECHNOLOGY-OVERVIEW) by FIRME AI CORPORATION.
