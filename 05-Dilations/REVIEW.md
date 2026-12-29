# Least dilations on the Dirichlet fibre

[Manuscript](Open-Dilation.pdf) and [source](Open-Dilation.tex). The fixed tuple includes all ordinary and all uniform intermediate exponents. The system carries the period. Roy's bounded-error correspondence alone does not attach a canonical dilation to a direction.

## Results to test

1. **Reachability.** Check the strict gaps and both endpoint tests in Proposition 5. The common-level construction maximizes all prefix sums at a fixed total on each component. The cost comparison uses this fact at both endpoints of every intersection with an ordinary piece. Look especially at frozen positions and contacts with equality across a gap.
2. **Complexity.** The vertex deletion argument uses the closure of each nonempty system of linear constraints separately. An empty strict branch cannot be resurrected by closure. At a collapsed rise check the chain of ties before deleting it. An open problem is whether the power alternative can actually occur.
3. **First dimension.** For dimensions four and five follow the two outer contacts on either side of the period. For the six-dimensional prescribed order check separately the two choices of t and the inequality p < z. The reversal example distinguishes fixing the order from optimizing over the orders.
4. **Open families.** Check the upper and lower bounds on the time of the middle contact. The impossibility argument needs a positive-length final piece into that contact. In higher dimensions it uses the frozen sum of the entire last group. Review the strict inequalities at the reference parameters and the direction of each perturbation.
5. The spectrum of a single pair in the earlier two-plane manuscript allows non-Dirichlet uniform values. Its discrete dilation phenomena therefore concern different data from the ray theorem here.

## A quick independent check

From this directory run `python verify_period.py`. The [standalone verifier](verify_period.py) reads [an explicit period](example.json), checks all moves and extrema using rational arithmetic, and tests whether the cyclic list of moving indices and switch-time ratios has a shorter period. It verifies a primitive 100-piece period at 16801/10000. No optimality claim is made for this piece count.

## Longer checks

Use Python 3.11 or later. [The general solver](dilation.py) uses the package z3-solver, tested with 5.5.0.0. It is installed only under the collection's local build cache in this workspace. The portable archive excludes that cache. [The explicit formulas](direct.py) are independent of Z3. All scripts below except verify_period.py and check_dilation.py import the solver or its helpers. The exact enumerations require assertions enabled.

    python dilation.py
    python dilation.py --decision 42/25
    python dilation.py --direct --out local-example.json
    python verify_period.py local-example.json
    python check_dilation.py --depth 200
    python check_solver.py --d 3 4 5 --cases 250 --seed 717241
    python check_examples.py
    python check_direct.py --cases 10000 --periods 100
    python check_high.py --top 50
    python check_long.py

* [Rational recursions](check_dilation.log) give 200 full periods and 333,810 moves with perturbations down to 10 to the power −200. Printed log residuals are floating point illustrations.
* [General solver tests](check_solver.log) cover 750 tuples in dimensions three through five. [Six-dimensional comparisons](check_examples.log) include the excluded endpoint, three perturbations and the forced reversal. The solver searches without the analytical shortcuts. A returned witness need not minimize the number of pieces.
* [Direct checks](check_direct.log) test 50,000 rational tuples, 500 full periods and the forced reversal. Of the 10,000 six-dimensional inputs, 334 exclude the ordered infimum. This count refers only to the prescribed order.
* [Higher dimensions](check_high.log) cover 135 full periods in dimensions 6 through 50, totaling 201,875 moves. These are examples from the open sets.
* Two earlier mixed random runs reached the 60-second solver timeout on long rational inputs. [The saved inputs](long_inputs.txt) include both and one similarly sized successful case. [Explicit bounds and reconstruction](check_long.log) resolve all three from the analytical results. These checks do not claim independent solver certification for a timed-out input.

## Formal boundary

[Endpoint.lean](lean/Endpoint.lean) proves 42 < 25L from the scalar assumptions at the three contact times and the alternatives for the incoming piece. [Deletion.lean](lean/Deletion.lean) proves the quantitative bound on weights for the finite deletion procedure. Its hypotheses include the affine ratio bounds, normalized positive lengths, bounded sums of slacks and an upper bound on the mass of each exterior vertex. The geometric reductions, general ray and asymptotic classification, constructions and applications require mathematical review.

[Endpoint replay](lean/Endpoint-replay.log) · [Deletion replay](lean/Deletion-replay.log). From the collection root run

    python 01-Mixed/lean/check.py --source 05-Dilations/lean --fresh Endpoint
    python 01-Mixed/lean/check.py --source 05-Dilations/lean --fresh Deletion
