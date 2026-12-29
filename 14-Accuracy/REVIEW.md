# Accuracy of prescribed minima

[Manuscript](Accuracy.pdf) · [LaTeX](Accuracy.tex) · [Trajectory companion](../12-Dimension/Trajectory-Dimension.pdf)

## What is new in this draft

The accuracy formula uses the given logarithms of successive minima sampled at endpoints of intervals. The two orders of limits distinguish a bounded multiple of the tolerance from an error negligible compared with it. An example in Section 3 explains why the optimal dimension of the class with bounded error can fail to be attained by any one representative.

[Section 2.3](Accuracy.pdf#page=4) is a direct place to start. Compare its Corollary 4 with the question above Theorem 4.3 and the caveat following Corollary 4.4 on [page 24 of the variational principle paper](https://arxiv.org/pdf/1901.06602#page=24). It proposes an endpoint expression for a single template class when one matrix dimension is one. Check negation and reversal for a column, the invariance of the contraction rate, and the omission of properness when the target class also admits rational dependencies. This connection identifies the mathematical question. It does not settle bibliographic priority.

The range theorem treats all powers between zero and one on the same direction with diagonal normalized limit. Section 5 refines this in dimension two. If the two dimension curves agree for every positive error constant at one fixed power, their common values determine an entire probability law. Both the endpoint masses and the atom at a threshold matter.

## Review checklist

1. Compare the change of variables, bounded perturbation hypothesis and contraction index with [Das, Fishman, Simmons and Urbański, Section 4](https://arxiv.org/abs/1901.06602). The upper bound for little order uses divergence of the tolerance. The bounded-error case belongs to the big order formula.
2. Check the two limit orders in the epoch construction. Earlier coarser optimization dominates the finer grid from the very beginning of the next epoch. The constants for big order are allowed to depend on the comparison direction.
3. For each of the two target distributions, check the three-way splitting of every atom. An interval near a power must exclude the power itself before passing to small neighbourhoods. Individual comparison paths may depend on the power. The reference path is fixed before that choice.
4. In the planar constant problem the threshold divides the gap by twice the allowed coordinate error. Atoms on the threshold contribute to the cumulative distribution using the right derivative. The limits at zero and infinity have separate arguments. The proof assumes a diagonal limit and an exponent strictly between zero and one.

## Checks

From the collection root run the following. The Lean program needs the checkout specified in the [verification note](../01-Mixed/VERIFICATION.md).

    python 14-Accuracy/check_accuracy.py
    python 01-Mixed/lean/check.py --source 14-Accuracy/lean --fresh Clip

The [finite checks](check_accuracy.log) use a dynamic program retaining gap and last sign of motion. All 2,010 integer tent problems gave the predicted maximum tied time. For 1,200 finitely supported laws, 14,594 exact right-slope and cumulative probability checks passed. The script also computes all four values at the split in Figure 1.

[Clip.lean](lean/Clip.lean) checks the scalar error bound, the clipped gap, exact increments between successive atoms, and inversion for finite lists. See the [replay](lean/Clip-replay.log). The endpoint bounds in [Overlap.lean](../12-Dimension/lean/Overlap.lean) concern the local optimization. The variational argument, general probability laws and range theorem have no formal verification here.
