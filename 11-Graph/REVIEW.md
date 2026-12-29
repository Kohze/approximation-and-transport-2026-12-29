# Recurrence and logarithmic frequencies

[Paper](Recurrence.pdf) · [LaTeX](Recurrence.tex) · [Dimension follow-up](../12-Dimension/Trajectory-Dimension.pdf)

## What is new relative to the project notes?

The 14 December workspace note in intermediate_spectra_graph/effective-net.md already gives a finite approximation of the classical joint spectrum. The proposed advances here concern entire limiting trajectories and empirical laws, quantitative control of elapsed logarithmic time, simultaneous prescription of the two kinds of limits, a smaller algorithm for single-time means, and an explicit open gap thickening a previously studied one-dimensional fibre. The original note remains in place. The paper gives the rules and proofs needed here.

## Review priorities

1. Check the reset at a bottom edge. A periodic lift is cut immediately after that reset. The last reset is therefore part of the closing period. The randomized test caught an omitted final reset in the first version of the exporter. This was corrected before the archived run. The exclusion test does not use a periodic lift.
2. Check the time parameter. Vertex times are logarithms of rounded, capped row sums. Replacing the sum of durations by independent approximate edge times would accumulate errors. The exact telescope rules this out.
3. The word graph carries all translates of all its two-sided walks. A single walk need not display every infinite continuation, but every central window is approximated using the recurrent word on its two sides.
4. The terminal modification in Section 6 must preserve both orders and legal switches. At the joins, keeping the complete limiting marked trajectory prevents extra limiting windows. Agreement of one-time configurations alone would not ensure this.
5. The proof of unrestricted laws does not need the word graphs. It uses diagonal connectors, with a small additive translation of the coordinates before attachment. The net tour and the nearly constant diagonal portion carry vanishing fractions of time.
6. In the box exclusion the interval for a contact uses the entire row duration. Only the exclusion inequalities use the extra equality at arrival. A positive test at a fixed mesh does not certify membership.

## Evidence

[Levels.lean](lean/Levels.lean) · [Fresh kernel replay](lean/Levels-replay.log)

The Lean module checks integer deficit updates for visible and erased steps, guard bounds, the effect of preparing all clipped entries, and a scalar potential decrease. It does not formalize the graph algorithm, infinite walks, the clock estimate or the realization and compactness arguments.

    python 01-Mixed/lean/check.py --source 11-Graph/lean --fresh Levels
    python 11-Graph/check_clock.py --trials 10000
    python 11-Graph/gap.py 24,132,100,80,100 24,132,100,50,50 24,132,100,150,150
    python 11-Graph/verify_gap.py

Use the collection root. The [clock test](check_clock.log) checks 992,640 edges and 1,170,127 lifted pieces. It includes 131,201 departures from the clipped class. The largest floating-point discrepancy in the accumulated logarithmic time was 1.50 × 10⁻¹³ or less. True coordinate integrals on each linear piece are compared with the edge and rational-proxy estimates. The finite computations do not prove the uniform bound.

The [general solver](spectrum.py) uses integer bounds and iterative Kosaraju search. In [the example driver](gap.py), the first two arguments within each tuple are the reciprocal mesh increment and cutoff. The third is the reciprocal relative tolerance and the last two are endpoints in tenths. The [general run](gap.log) and [independent run](verify_gap.log) agree. The [independent program](verify_gap.py) enumerates four-coordinate inequalities explicitly and uses SciPy's sparse strong components routine. Both find 550,277 retained vertices and a single eligible component of size 11,890. Its contact mask is 6 out of 7. Both use a finite computational argument, without kernel certification.
