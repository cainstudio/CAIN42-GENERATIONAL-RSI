# CAIN-42 generational RSI: is each generation better at solving, and at improving?

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED**

This is the public record of CAIN-42's generations. Each one is measured on two separate axes, and a higher number is never treated as proof of more intelligence.

| Axis | Finding so far |
|---|---|
| **A. Solving** | Better in a stable world: 13.1% of new puzzles solved in generation 0, 30.4% in generation 7. The same engine inheriting nothing stayed near 13%. **Growth slowed:** later steps were smaller than early ones |
| **B. Improving** | **Not measured yet.** [IMPROVER-1](https://github.com/cainstudio/cain42-improver-1-self-improvement-test) tests it and is still running |
| **When the world changes** | Generations got **worse**: -2.2 points when one hidden rule changed each generation, -5.8 when all of them did |

**[Open the dashboard](https://cainstudio.github.io/CAIN42-GENERATIONAL-RSI/)** · [Answers to the 15 questions](REPORT.md) · [All entries](registry.jsonl)

## Check it
```
git clone https://github.com/cainstudio/CAIN42-GENERATIONAL-RSI && cd CAIN42-GENERATIONAL-RSI
./verify.sh
```
It needs only Python 3, takes a few minutes and ends with `PASS`. `./verify.sh PATH_TO_CIE1_CLONE` also redoes the numbers from the raw files of [CIE-1](https://github.com/cainstudio/cain42-cie-1-inheritance-study).

## What is in it today
32 generations: eight in each of four conditions. All come from one published study, CIE-1, with 48 separate lineages per condition. In that study a generation inherits finds and inventions; **its program code does not change**. New runs by a new generational engine will be added later.

## How a generation earns a label
Labels are worked out by [genreg.py](genreg.py) from the recorded measurements. Nobody can type one in.

| Label | Needs |
|---|---|
| PROPOSED | An entry with a parent, a frozen checkpoint, costs, evidence and limits |
| EXPERIMENTAL | Axis A measured |
| REPRODUCED | Passed a planned test on fresh seeds, for no more work than its rival |
| TRANSFER-QUALIFIED | The same, on unfamiliar task families |
| INHERITANCE-QUALIFIED | The same, for what later generations inherit |
| RSI-QUALIFIED | Its improver beats the original from the same start, scored by someone else |
| COMPOUNDING-QUALIFIED | Both of the above, and better on both axes three generations in a row |
| INDEPENDENTLY REPLICATED | An outside person repeated it |

**Now:** in the stable world, generation 1 is REPRODUCED. Generation 7 is REPRODUCED and INHERITANCE-QUALIFIED, from a test that covers generations 1 to 7 together. Everything else is EXPERIMENTAL. No generation is RSI-, transfer- or compounding-qualified.

No generation is trusted yet. Trust needs approval by a named person who did not make it, and can be rolled back without deleting anything. The tool records the name but cannot prove who typed it.

## The planned rungs, G0 to G10
These are goals, and not the same thing as the CIE-1 generations above.

| Rung | Goal | State |
|---|---|---|
| G0 | Frozen starting point | Being built: the common core |
| G1 | Better solving | Shown only in made-up puzzles |
| G2 | Better improver | Test running (IMPROVER-1) |
| G3 | Better research process | Not started |
| G4 | Combining what worked | One small test: the [combination did not beat its best part](https://github.com/cainstudio/cain42-unified-loop-demo) |
| G5 | Better improvement architecture | Not started |
| G6 | Choosing methods by need | One test: +1.7 points, below its pass mark of 2 |
| G7 | Unfamiliar fields | Not shown |
| G8 | Compounding | Not shown. Growth slowed |
| G9 | Choosing its own research | Not started |
| G10 | Full comparison with G0 | Not started |

## The 14 software parts
| Part | State |
|---|---|
| Generation registry, lineage manager, cost record, qualification rules, evidence ledger, rollback record, dashboard | **Working here**, with 17 tests |
| Frozen checkpoints | Partial: recorded by commit and hash, not stored here |
| Inheritance engine, solving test | Working in [CIE-1](https://github.com/cainstudio/cain42-cie-1-inheritance-study), not connected to this tool |
| Improver test | In [IMPROVER-1](https://github.com/cainstudio/cain42-improver-1-self-improvement-test), not connected |
| Successor builder | Planned |
| Transfer test between fields | Planned; a small version is in the [loop demo](https://github.com/cainstudio/cain42-unified-loop-demo) |
| Research scheduler | Not started |

## Add a generation
Call `Registry.load('registry.jsonl').register(...)`, then `save()`. Entries are chained by hash and hold the parent's hash. Either axis may be `"not measured: reason"`. Corrections are new entries.

Anyone can rebuild a whole chain from scratch. To detect that, compare the last hash with the one in the release notes.

## Starting evidence
Before new generations start, the older findings were [checked at their sources](https://github.com/cainstudio/CAIN42-OMEGA-ULTIMATE-RSI-INTELLIGENCE-LOOPS/blob/main/stage0/FRONTIER_CHECK.md). Every number was real, but the often quoted +15.77 points came from a weak rival.

Part of [CAIN-42](https://github.com/cainstudio/CAIN-42-INVESTOR-AND-TECHNOLOGY-OVERVIEW) by FIRME AI CORPORATION.
