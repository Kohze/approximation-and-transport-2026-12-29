# Dimension from limiting trajectories

[Paper](Trajectory-Dimension.pdf) · [LaTeX](Trajectory-Dimension.tex) · [Graph companion](../11-Graph/Recurrence.pdf)

## Scope and suggested order for review

The main result proposes to evaluate the [Das–Fishman–Simmons–Urbański variational principle](https://arxiv.org/abs/1901.06602) for a full sublinear equivalence class. The same two dimensions then apply at every compatible specification of the empirical laws with the same limiting trajectory set. The dimension theorem, the optimization lemma and the explicit examples do not depend on the new graph classification. The general effective approximation and periodic density results use that companion.

1. Check the normalization for one row, d minus one columns. A tied moving block beginning at rank i has rate d minus i. Reversing the matrix convention would change this rate.
2. In the endpoint lemma check the treatment of touching height intervals. Two intervals meeting only at an endpoint must stay in the same connected component. Traversal in ascending height inside a component, and descending order between components, allows both joins.
3. The bonus terms are integrals against moving heights. The mesh proof uses a monotone Lipschitz coordinate and does not assume a finite decomposition of the limiting trajectory into tied intervals.
4. The changing logarithmic grid is important. At a new grid point all earlier cells of a coarser mesh are unions of finer cells, giving an inequality on the entire past. Optimizing each new epoch in isolation would leave the lower rate at the joins uncontrolled.
5. The polynomial result approximates distance to a compact set of exponents and lower bounds on dimensions. It gives no general algorithm for exact dimensions on a boundary fibre. Check the two directions of the budget recursion, including the use of symbolic sampling times to lift the walk.
6. In the two-symbol example both extremal histories must recur, even for an empirical measure concentrated on just one periodic orbit. One can isolate the example and read it independently after the main theorem.

## Finite and formal checks

[Overlap.lean](lean/Overlap.lean) · [Replay](lean/Overlap-replay.log) · [Budget.lean](lean/Budget.lean) · [Replay](lean/Budget-replay.log)

The formal proofs cover scalar overlap, refinement, perturbation estimates and error propagation for the approximate average. The optimized continuous segment, time changes, use of the variational principle and dimension results remain written mathematics.

    python 01-Mixed/lean/check.py --source 12-Dimension/lean --fresh Overlap
    python 01-Mixed/lean/check.py --source 12-Dimension/lean --fresh Budget
    python 12-Dimension/check_sweeps.py --side 13
    python 12-Dimension/finite_dimension.py

Run from the collection root. The [dynamic program](check_sweeps.py) explores integer rows with 2 to 12 entries and maximum allowed height 13 minus the number of entries. It recursively optimizes legal unit block moves without using the sweep formula and compares the optimal value and extremal joining heights with a separate sweep routine. The [recorded run](check_sweeps.log) covers 2,666,170 distinct comparable endpoint pairs, 9,653,448 dynamic program states and 38,989,295 transitions. Its word count is obtained recursively, not by listing each word. These checks do not address real-valued segments directly.

The [finite model implementation](finite_dimension.py) uses the base graph and iterative component routines in the companion directory. All arithmetic decisions are exact. The [example run](finite_dimension.log) is deliberately small. At m = 8 the two-dimensional example already has 34,970 lifted vertices and 1,401,140 edges. The general error estimate exceeds the ambient diameter at these demonstration meshes. The printed distance intervals enclose distances to the finite models only. They are useful for testing the code and should not be used as measurements of the infinite spectrum.
