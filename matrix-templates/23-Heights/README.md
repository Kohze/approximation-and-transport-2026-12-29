# 23 · Separated observations of successive minima and the dimension of a prescribed path

The first theorem applies to one linear form, one row per disjoint height interval and growing tolerances. It includes a time inside an unfinished observation. The inverse problems in Section 5 impose further hypotheses. In particular the packing versus Hausdorff comparison in Sections 5.2–5.3 takes the tolerance equal to the interval height before multiplication by the accuracy parameter.

## Reproduce the checks

Use Python 3.11 or later with assertions enabled from this folder. Keep the sibling 18-Windows directory for the exact simplex routine. Full runs can take several minutes.

```
python heights.py --max-d 9 --height 5 --random 45000
python paths.py --max-d 6 --trials 12000
python scales.py --max-d 14 --trials 7
python regret.py --max-d 1200 --lp 104 --extra 2000 5000 20000
python tradeoff.py --max-d 48 --trials 7 --lp 21 --large 100 10000 1000000
```

* heights.py checks inequalities for ordered rows, including rows outside both boundaries. The counts distinguish nominal observations, comparison rows and partial tests.
* paths.py independently optimizes over ordered integer paths, keeping only prefixes admitting a feasible continuation. It checks the lower bound at every integer time and equality when the balanced observation rows are integral. A strictly larger loss on a coarse grid is allowed in the remaining cases.
* scales.py runs every maximal chain through the requested dimension. It checks reconstructed curves at endpoints and midpoints against an independent sweep of the clipping level.
* regret.py checks the uniform-excess formula by independent rational linear programs for the smaller dimensions and a Taylor enclosure of the exponential for all runs.
* tradeoff.py solves the two-bound test via the mass formula. For small dimensions it compares each line with a separate rational program. The large examples use the simplified formula valid above the stated threshold, with unnormalized Hausdorff excess one.

## Exact feasibility examples

```
python scales.py three.json
python scales.py impossible.json
python scales.py split.json
python scales.py two-scales.json
```

Use a list of [mass, scale] pairs for scales, writing infty as a JSON string when needed. Use strings for fractions, positive constants and the normalized L and U bounds from Section 5. The corresponding -result.json files contain a witness mixture for each attainable face and a Farkas multiplier for each infeasible face. Constraint order is upper bounds, negated lower bounds, then the positive and negative mass bounds for each scale in input order. For the chosen face one inequality is tightened to force equality. Every output uses exact arithmetic. The number of chains and columns grows quickly.

| Case | Expected | Reason |
|---|---|---|
| three | feasible | The middle height gives a response impossible to obtain from mixtures of two heights. |
| impossible | infeasible | At positive radius the first requested reading is below the pointwise minimum. |
| split | infeasible | Each reading is attainable separately, but the first two require different splits. |
| two-scales | feasible | The lower and upper faces allow different laws with the same scale distribution. |

The companion files ClippedRow.lean and UniformExcess.lean each check selected algebraic steps. See the hypotheses of each theorem for the exact scope. The path arguments, limit passages, priority and the full results require independent review.
