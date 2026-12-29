# Review priorities for the finite tail

The manuscript proves its own passage from limiting states to systems. The only required external theorem in this direction is Roy's correspondence. Earlier project work on uniform tuples motivated the choice of witnesses. The elimination algorithm for that problem is no longer an input.

## What to check first

1. At a positive uniform cut the switching state must have positive (m+1)-st coordinate. The strict condition matters even if some initial averages vanish.
2. Follow the actual order of unit moves in the clamped construction. Verify both ratios during the long frozen part and the short transition to the terminal state. In particular allow the target to be on the boundary of the ordered simplex.
3. At renewal, check the change of scale of the first z coordinates. A finite path cannot leave a zero coordinate on an infinite sequence of periods and still have the required unbounded first component.
4. Distinguish exact periodic realization from asymptotic realization at equality in an adjacent inequality. The finite threshold is sufficient. Its optimal value is open.

## Evidence

[System tests](check_systems.py) visit rational witnesses, track the renewal steps and check switches and bounds on every linear piece. Reproduce with the default seed and --cases 10000. Test instances are generated from ordered vectors. They do not sample all feasible parameters. [Excursion tests](check_excursions.py) concern an earlier local construction.

[Peak.lean](lean/Peak.lean) treats an abstract sequence of lower and upper runs. The conversion from a period and its peaks to those hypotheses remains a written argument. The [kernel transcript](lean/Peak-replay.log) is for this module alone. From the collection root run

    python 01-Mixed/lean/check.py --source 03-Uniform/lean --fresh Peak

## The finite-dimensional faces

Section 1.1 uses increasing differences to recover the common witness list from a ratio vector, then varies the two outer caps to expose k−2 independent facets at once. The phrase open set concerns all k uniform data. Each outer equality uses its own witness. The periodic realizations use the strict adjacent inequalities on the edge.

[Three.lean](lean/Three.lean) gives an equivalence after eliminating the common ordered list at k = 3, m = 0. Its second statement specializes to the exact polygon in Figure 1. It assumes positivity and the ordinary adjacent bounds. Existence of approximating directions is outside both Lean statements. [Replay](lean/Three-replay.log).

    python 01-Mixed/lean/check.py --source 03-Uniform/lean --fresh Three

[Alternative path run](check_systems_alt.log) used --seed 731947 --cases 4000 --rounds 2 4 15 32 and covered 2,527,676 linear pieces. It is an independent seed for the same implementation.

[Local replication](systems-local.log) of the original 10,000-case seed finished on C at 17:40 CET. The counts agree with the first run.
