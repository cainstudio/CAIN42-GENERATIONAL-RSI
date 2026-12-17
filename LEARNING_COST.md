# Does learning repay what it costs?

**Yes in three of four conditions, in one study of made-up puzzles. Where it lost, the cost of learning was not the main reason.** The gains below are in points of tasks solved, for generations 1 to 7 of [CIE-1](https://github.com/cainstudio/cain42-cie-1-inheritance-study), with 95% intervals over 48 lineages.

| Condition | Solved with learning | Never learning, same total work | Net gain | Work spent on learning |
|---|---:|---:|---:|---:|
| The world stays the same | 26.1% | 7.2% | **+18.9** [+17.4, +20.4] | 3.8% |
| One hidden rule replaced each generation | 13.9% | 7.5% | +6.3 [+5.7, +6.9] | 2.8% |
| All hidden rules replaced each generation | 8.7% | 6.7% | +2.0 [+1.7, +2.2] | 2.3% |
| Tasks share nothing | 20.3% | 23.2% | **-2.9** [-3.2, -2.6] | 3.0% |

The first and last net gains were planned tests (T3 and T11). The other two were calculated afterwards.

## What this says
- **The bill was small.** Learning used 2 to 4% of all work.
- **The loss came from bad guidance.** With nothing shared between tasks, learning still cost only 3% of the work, yet solved 2.9 points fewer. The likely reason is that it pointed the search the wrong way. This was not tested separately.
- **Inheriting is a separate choice from learning.** When all rules changed, learning afresh within a generation still paid. Inheriting from the parent made it 2.6 points worse [-3.1, -2.2].

## Why other CAIN-42 studies did not repay
In the [V13 audit](https://github.com/cainstudio/cain42-v13-fair-baseline-audit), learning took 38 to 63% of all work, spread over only 44 to 54 test tasks per seed. With that cost left out, learning led on strings and grids. With it included, no advantage was shown. So the size of the bill, and the number of tasks that share it, probably matter. The two studies differ in other ways too.

## The next test worth running
Teach the engine to notice early that its knowledge is not helping, and to stop using it. Success would mean no loss when tasks share nothing (now -2.9) and no harm from inheriting after a full change (now -2.6), while keeping at least 90% of the stable-world gain. CIE-1's own choice between methods, made task by task, was not enough. In the small [unified loop](https://github.com/cainstudio/cain42-unified-loop-demo), a second memory that doubts the first recovered 22.9 points after a misleading inheritance, for almost no cost when the inheritance was good. Trying that here is the obvious next step.
