# Fourier paper review

## Claims by measure convention

The central estimate is an assertion about a single measure. For the set of numbers with precisely the given exceptional limits, the measure gives that set probability one. Its support is proved to be contained in the set of numbers exhibiting at least those exceptional limits. The upper bound applies to any measure charging even the latter set. This distinction also applies to the all-prime and partial-data corollaries. The compact sets in the inverse theorem are actual closed supports.

## Literature checks

* [Fraser](https://arxiv.org/abs/2210.07019) introduces the spectrum of a measure, with the Fourier and energy dimensions as endpoints. The draft uses the capped version.
* [Carnovale, Fraser and de Orellana, Theorem 3.1](https://arxiv.org/pdf/2403.12603#page=4) provides the discrete formula when the measure lives in a compact subinterval of the open unit interval. The fixed interval J enforces this hypothesis.
* [Ekström, Persson and Schmeling](https://arxiv.org/abs/1406.1480) discuss the distinction between variants of set Fourier dimension. The proof here uses null events to avoid an unsupported countable-stability step.
* [Hambrook](https://arxiv.org/abs/1604.00411), [Cai and Hambrook](https://arxiv.org/abs/2403.19410) and [Tan and Zhou](https://arxiv.org/pdf/2604.13868) are relevant to the construction and Fourier dimension of limsup sets. The distinguishing target here is simultaneous control of an entire moment spectrum together with exclusion of extra exceptional subsequences. These searches do not establish priority.

## Arithmetic checks

Run python check_blocks.py with NumPy installed. [The recorded run](check_blocks.log) compares 131,327 coefficients of reduced residue indicators with the Möbius divisor formula. The maximum absolute FFT discrepancy was below 1.2 × 10^(-13). Integer checks of the absolute Ramanujan sum bound covered 540,672 combinations of P, R and nonzero k, including nonsquarefree P, plus 825 dyadic power moments. These controls check finite examples. They do not address convergence.

## Points for independent review

1. At exponent zero the normalized block norm is a maximum. Check all estimates for r tending to infinity, including the convolution by the previous density.
2. The loss from the divisor bound must be chosen anew at each stage. The strictly increased endpoint exponents of the perturbed pair give one positive slack for the whole interval of parameters at that step.
3. The discrepancy for the next stage must be smaller than both the current child length and the test interval width. This is the reason for the exponent 7/8 and the choice of fourth powers in the scale rule.
4. The exponent in the upper bound uses the number of frequencies divisible by a common prime product and the number of divisors per frequency. These two counts play different roles.
5. The sharp ratio in the two-observation example is an envelope over alternative measures. The example's optimization is a linear-fractional problem on a triangle, so the three vertex evaluations can be checked directly.
6. The inverse theorem is restricted to spectra of the family D(K). It makes no claim to classify all possible Fourier spectra of compact subsets of the real line.

## Compact exact supports

The additional theorem in Section 8 is stronger than the full-mass assertion in specific ranges. The pruned measure has closed support inside the exact set. The entire spectrum is now proposed for Δ ≥ max(1/t, (3−t)/2). Outside that region the proved sharp range includes 1/m ≤ θ ≤ 1 whenever 2m(1 − Δ) + Δ ≤ 1+t. The improved estimate at θ = 0 for t > 1 outside the region is a lower bound. Simultaneous sharp compact realization below this threshold remains open here. The threshold is optimal for the displayed four inequalities only.

* Coincident fractions are excluded using the normalized error at the chosen center and monotonicity under reduction. Check the uniform choice of thresholds separately for each fixed j before taking j(q).
* The bound for the derivative of the cutoff product uses the nonnegative expansion of a product of sums. Bounding each summand separately before applying Cauchy–Schwarz loses a factor growing with Y.
* The Fejér comparison applies to convolution powers of positive measures. At the endpoint mD = 1 convergence uses the extra exponential saving. The final pointwise estimate also retains log-power savings when t = 1.
* The compact examples in the inverse theorem need only inclusion of the exceptional data. They are logically independent of Section 8.

## Profile and constant extensions

Section 6 now also considers the entire weighted profile on the prime weights tending to zero. A single measure suffices in this case. On each finite cube take the unique affine support at a dense set of differentiability points above height one. Every measure charging the prescribed set is bounded by the score of each such support. Extending by zero and taking the relative closure supplies one choice of exceptional limits for all parameters. The resulting finite-difference inequalities recover the Hausdorff test of the first draft at θ = 1. Partial finite observations may still exhibit a change of optimizer.

Section 10 separates two subsets of the same maximal-gap profile and the same Hausdorff dimension for every t > 1 and c > 0. Both prescribe the ordinary liminf c. In the absolutely normal construction each prime has infinite mixed normalized liminf. In the absolutely non-normal construction all integer bases have mixed normalized liminf c. The first uses denominator-dependent bumps and the second cites the independent construction in [Sharp-Decay](../04-Normality/Sharp-Decay.pdf). Check the error at the chosen centers, the escape to infinity of M/M_p for each fixed p, and monotonicity of both normalized errors under reduction. A classification of all possible constants remains open in these drafts.

## Progression estimate in Section 8

The new compact proof uses two different orders for expanding the same product. The head groups denominators by reciprocal support width. The tail uses denominator order. Review the bound for zero differences among the three modular coordinates separately from the nonzero estimate. The two are balanced at different cutoff exponents. The supremum defining dimension permits taking a sequence of strict powers approaching the stated value.

    python 02-Fourier/check_progressions.py
    python 01-Mixed/lean/check.py --source 02-Fourier/lean --fresh Progression

The [finite checks](check_progressions.log) enumerate 9,261,000 phase triples over 8,000 choices of denominators, test 6,732 Parseval projections and solve 8,400 rational optimization problems by pairwise line intersections. This includes 200 cases exactly on the threshold. [Progression.lean](lean/Progression.lean) and the [kernel replay](lean/Progression-replay.log) verify elimination of the auxiliary exponent and the sharpness region for those algebraic inequalities. The harmonic analysis remains a written proof.
