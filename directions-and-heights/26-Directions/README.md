# 26 · What do the heights determine for a diagonal flow?

[Manuscript](Directions-and-Heights.pdf) · [LaTeX](Directions-and-Heights.tex)

The metric here is the expansion semi-metric. The proposed first theorem evaluates an individual class by a resolution limit. The second gives a test for equal heights to force equal class dimensions. The last theorem uses only sampled heights and a finite set of directions at each time. It does not assert a stopping rule for arbitrary infinite data.

## Solver

Run Python 3.11 or later with assertions enabled in this folder.

```
python directions.py affine.json
python directions.py blocked.json
python directions.py minorant.json
python directions.py transition.json
python check_directions.py --max-d 7 --height 6 --trials 64000
```

The -result.json files record exact outputs. The solver subtracts the mean from the weights. Input nodes, if used, must be ordered zero-sum rows divided by the mesh size. With K stages use K+2 rows including a look-ahead sample. Instead of nodes one may supply cut and runs. Each run is a number of steps and a slope for that prefix starting from height zero at time zero. All other heights interpolate linearly in the rank index between the two endpoints and the specified cut. Write rational numbers as strings. The optional start is A in the finite formula, defaulting to K. Output direction labels use centered weights and omit the external ranks.

For each state the algorithm retains the nondominated pairs of accumulated score and worst prefix average so far. A state with both entries at least as large can use every continuation of the dominated state. Each successful output includes a witness grouped by consecutive equal states. Only the finite objective is computed.

| Input | Feature |
|---|---|
| affine | A rank-five example allowing two different pairs with the same sum. |
| blocked | The scalar tests pass but the two required directions cannot follow one another. |
| minorant | The observed slope remains between the allowed slopes for too long. |
| transition | The central choice with higher score is unavailable. The finite answer can differ from the infinite value because small gaps are ignored. |

The independent checks enumerate ordered partitions until a discrepancy is found or the list is exhausted, compare the optimizer with exhaustive paths on small layered graphs, and calculate seven single cycles. [SampledSlopes.lean](../checks/SampledSlopes.lean) covers the separated-slope inference, an error sum with marked exceptions and the hull activation inequality.

Prepared with OpenAI Codex. The results require independent review, including the use of the general-flow variational principle and the priority of the proposed formulas.
