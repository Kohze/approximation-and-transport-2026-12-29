# Reading and testing the perturbation argument

[Manuscript](Noise-Response.pdf) · [LaTeX](Noise-Response.tex)

The statistic compares two population squared Wasserstein distances to a fixed standard Gaussian. Its sign at finite sample size is unrestricted. In the first theorem only the rate bound is assumed. The finite comparison result uses additional moment and frequency hypotheses.

## Where the proof needs scrutiny

1. **Loss in the tails.** The scaled displacements need not have uniformly integrable squares. The difference of the two displacement fields does have that property by monotone coupling with the added noise. The first cutoff is therefore applied to the difference of the costs. Interchanging this step with separate tail removal would change the argument.
2. **Moving frequencies.** The phase of the characteristic function can oscillate strongly near a small local minimum of its gap. The proof needs the packet estimate with phase, plus control of leakage from outside a compact frequency range after the spatial cutoff. Both should be checked independently for laws with only the initial transport bound.
3. **Dense jumps.** The inversion uses atoms of a distributional derivative. There may be no interval separating one knot from all other knots. The finite comparison proof first discards very high marks, then interpolates the analytic expressions on separate sides of a knot. The sampling rule requires extremely small tolerance.
4. **Quantitative theorem.** Review the tilted estimate after both truncations, the affected low cumulants, the summation over large frequencies and the return to the original variables. The finite comparison concerns exact costs up to a deterministic tolerance. No estimator based on a single sample is supplied.
5. **Ideal norms.** The last corollary identifies multiplicities for one quadratic field from the exact profile. A mass at norm N decays like the exponential of a negative constant times N². High norms will be invisible in ordinary floating point plots.

## Reproduction

Run from the collection root using NumPy, SciPy and SymPy.

    python 06-Noise/check_signs.py
    python 06-Noise/check_probe.py
    python 06-Noise/figure_signs.py
    python 06-Noise/check_ideals.py --limit 100000

The [atomic calculation](check_signs.log) integrates the step quantile against the Gaussian quantile. The [smooth perturbation](check_probe.log) uses Fourier inversion of the full characteristic function followed by an integral of the Gaussian isoperimetric function. At n = 2048 the two grids give 0.01676492 and 0.01676487, compared with the limiting profile evaluated at n, 0.01675623. The [figure coordinates](figure_signs.log) use additional sample sizes. The grids provide a convergence diagnostic without certified quadrature errors.

The [integer check](check_ideals.log) compares the first 100,000 coefficients by counting representatives and summing a quadratic character over divisors. Of these norms 16,043 have nonzero coefficient. The same program checks the spline and jump constants symbolically.

All proofs are for review. No formal certification or novelty determination is claimed.
