# All limits with congruence conditions

[Manuscript](All-Limits.pdf) · [LaTeX](All-Limits.tex) · [Prime-grid background](../09-Counts/Prime-Grids.pdf)

## Reading guide

The underlying observations are normalized counts of coprime pairs as measures on the plane. A limit means convergence against compactly supported continuous tests along a common subsequence for every fixed modulus and congruence class. The scale ratio is two and t is strictly bigger than one.

* The line formula records a signed shortest vector together with a compatible family of primitive residue pairs. Simultaneous sign reversal leaves all the data unchanged. The support at modulus one recovers the vector up to sign. After choosing its sign, the residue classes on the line of index one determine the label modulo each integer.
* The matching condition on the two axes comes from following the same rational through a long visit near zero. Its entry and exit can have separate magnitudes, but their unoriented labels must agree.
* The exact Hausdorff gauge law applies to prescriptions containing something other than the area limit. For the area limit by itself the unconstrained set has full Lebesgue measure. After imposing exactly one exceptional mark, the area-only family obeys a different test, by lower logarithmic gauge order. It may have infinite measure even when the measure of every nontrivial prescription is zero. The proof uses slightly smaller approximation orders increasing to the target.
* The synchronization result fixes the entire family of unlabeled limits first. It uses a specific choice of congruence representatives. The line weights on a grid with forced prime powers then lose exactly those indices divisible by a forced prime.
* The Fourier theorem is a separate construction. It supplies full mass on the exact set with a decay improvement at the dimensional exponent. It makes no claim that the entire closed support satisfies the exact prescription. The logarithmic averaging method is related to [Fraser and Nguyen](https://arxiv.org/abs/2409.02854). Optimality of the additional factor for Fourier decay alone is open here. The exact-order area-only family admits any prescribed subpower improvement simultaneously in both estimates. The corresponding interval estimate would be impossible for some such improvements in a nontrivial prescription.

## Review priorities

1. Check both directions of the closed-set classification, including the case when there are no points off the axes and when there is no finite point at all.
2. In the lower bound, disjoint denominator windows and rational separation keep the loss to earlier scales small uniformly over arbitrarily many chosen scales. The choice of scale must have the same probabilities in every parent. This is what permits the conditional sieve without multiplying its bound by the number of scales.
3. For the gauge conclusion, check the summation over children shorter than the testing interval, the power of the logarithm in the critical example and the use of a common scale for upper box dimension.
4. In the Fourier proof, the full and excluded progressions have different periods. Check the normalization of the zero mode and the convolution with the old density. The constants for each stage must be fixed before the new scales. The unaveraged conditional product limits can have different masses. They are integrated before the final normalization.

## Reproduction

[Labels.lean](lean/Labels.lean) · [Fresh replay](lean/Labels-replay.log)

The Lean module proves the determinant line identity, uniqueness of the basis coordinates and recovery of a column from the determinant-one tests over an arbitrary commutative ring with primitivity expressed by a determinant-one partner. The asymptotic line density, construction, Fourier and gauge theorems remain written proofs.

    python 01-Mixed/lean/check.py --source 10-Limits/lean --fresh Labels
    python 10-Limits/check_patterns.py
    python 10-Limits/check_patterns.py --figure 5
    python 10-Limits/check_labels.py

Use the collection root for all commands. The Python scripts need only the standard library. The Lean command uses the separate pinned Mathlib checkout.

The [quadratic example](check_patterns.log) tests point membership by integer signs in the field of the square root of two. At M = 2048 the normalized primitive count is 9.612305 versus the limiting 9.609476. With even denominator and odd numerator the two values are 3.805664 and 3.804738. The input changes with M. This illustrates the geometric counting lemma in isolation.

The [label experiment](check_labels.log) distinguishes all 144,408 primitive residue labels for moduli 1 through 80 by exact sets of determinant-one partners. A second calculation compares 12,000 single-prime progression coefficients against the two predicted moduli, to a maximum numerical discrepancy of about 3.04 × 10⁻¹⁴. These are finite checks only.
