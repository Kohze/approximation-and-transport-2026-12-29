# Review priorities for Sharp-Decay

## Read the claims separately

1. **Sharp summability threshold.** The rate is w(log log(e^e + |ξ|)), where w is nonincreasing to zero and bounded below by an exponential. Integrability forces absolute normality almost everywhere. Divergence allows compact support consisting entirely of absolutely non-normal numbers. The proof of the latter statement uses the arithmetic construction, or the digit argument with no normal targets.
2. **Prescribed constants.** Every support point has the same positive liminf c along all denominators and along powers of every integer base at t > 1. In terms of the mixed norm the exponent is t+1. The hypotheses do not require infinitely many strict hits at the exact constant. The support dimension is 1/(1+t). The proof does not give the critical Hausdorff measure.
3. **Required powers only in S.** A base d is forced to be non-normal if the divisibility threshold ρ(b,d) is strictly below 1+t for some b in S. Outside this set, simultaneous normality holds almost surely for the constructed measure, including at equality. It need not hold on the entire support.
4. **Compatible requirements without power constraints.** A distinct construction works with arbitrarily high Frostman exponent below one. It gives non-normality everywhere on the closed support in prescribed bases and almost sure normality in every prescribed compatible base. The independence condition concerns powers, not the greatest common divisor.

## Sources and novelty checks

* [Pramanik and Zhang, Measures supported on partly normal numbers, p. 9](https://arxiv.org/pdf/2408.03473#page=9) discusses the inverse triple logarithm in the absolutely non-normal case and the question of optimality. Their general theorem on compatible bases is an essential comparison. The new proposal concerns the exact decay threshold, the quantifiers for the support and the arithmetic constants.
* [Hochman, A short proof of Host's equidistribution theorem, p. 2](https://math.huji.ac.il/~mhochman/preprints/Host-alternate-proof.pdf#page=2) gives the multiplicatively independent version used in Section 6. The comparison measure is the circle difference of independent Bernoulli expansions. Check ergodicity as a factor of the joint shift, the cylinder bound and positivity of all its Fourier factors.
* [Bugeaud, Haynes and Velani, §4.2](https://arxiv.org/pdf/0909.3923#page=12) motivates the endpoint gap. [Bugeaud and Moreira](https://www.impan.pl/en/publishing-house/journals-and-series/acta-arithmetica/all/146/2/82745/sets-of-exact-approximation-order-by-rational-numbers-iii) distinguish exact approximation sets. Here the ordinary liminf can be approached from above.
* This search is preliminary. No firstness claim is made. Check recent preprints on rates of decay of Rajchman measures, the sharp converse to the lacunary normality criterion and prescribed sets of normal bases before circulation.

## Places to try to break the proof

* The largest scale in each finite average may be enormous relative to its smallest. The cost of the new cutoffs has to be uniform in the upper cutoff. The dyadic telescoping proof pays P^λ Y^(1−t) for Y ≥ floor(P^κ). It relies on excluding zero determinants via the previous bump's strict margin.
* The weighted Fourier norm estimates must work for discontinuous w. The weights use the right endpoint of each frequency band. The estimates outside those bands use only the global logarithmic lower bound.
* Check the passage to a path for every support point and the separate argument with weak limits on open intervals for the Frostman bound. The finite branching cannot be replaced by an arbitrary countable union at one stage without an extra closure argument.
* In the positive-increment estimate isolate the high-frequency tail before summing over geometric times. Mere convergence of the comparison measure gives no summability rate. Only a bounded number of geometric times straddle the active digit block.
* Conditioning on excess zeros destroys digit independence. The majorant applies to the unconditioned law. Domination by twice that law is used only for integrals of nonnegative functions.

## Finite checks

[The check script](check_blocks.py) uses the Python standard library. The [run](check_blocks.log) covers 9,504 divisibility cases, 218,550 resonant pairs, 24,600 individual digit inequalities, 26,208 cells of conditional blocks and 3,048 consecutive frequency bands. The digit trigonometric comparison uses floating point. The cell-mass and variation comparisons use rational arithmetic. These tests do not verify limit passages, the literature claims or the theorems.

A further exact test uses t = 2 and c = 1 to intersect the right-hand grid intervals with the transition neighborhoods used for the cutoffs. Of 2,148 grid and denominator pairs, 227 had a positive intersection away from a coincidence. All 1,172 coincident centers were excluded by the margin. The test checks a coarse mass bound using uniform densities on the grid intervals. It does not model the full product with the preceding density.
