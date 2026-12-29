# Rare shifts and quantile spacings

[Manuscript](Rare-Shifts.pdf) · [LaTeX](Rare-Shifts.tex)

The data are population costs to the same standard normal law. A centered Bernoulli shift is added independently, and its variance is corrected explicitly. This is a different regime from both [fixed noise](../06-Noise/Noise-Response.pdf) and [two amplitudes](../07-Orbits/Transport-Orbits.pdf).

## Claims and boundaries

* The exact identity gives an average over a universal distribution of pairs of quantile indices. Its right derivative is a weighted distribution of spacings.
* In the fixed-law rare limit the lower endpoint must be finite for the stated recovery result. Without it the limit vanishes. Translating the input changes none of these measurements.
* In the exponential regime one-sided exponential integrability is enough for uniqueness from a single limiting curve on any interval starting at zero. When the relevant Laplace transform is infinite at every positive argument, that limiting curve is zero. Analytic continuation in the uniqueness proof is potentially unstable.
* The intermediate correction is relative to the actual Gaussian response at the same probability. Its size condition depends on the first nonmatching moment. The exponential-scale logarithmic correction has separate interior tilt hypotheses.
* An exponentially small change of two squared costs can encode an order-one change of the normalized signal. These are population identifiability statements. The numerical strategy uses the known distribution function.

## Reproduction and review

Run from the collection root with NumPy and SciPy.

    python 08-Rare/check_pairs.py
    python 08-Rare/check_rare.py

The [pair check](check_pairs.log) compares 3,000 randomly generated finite laws by integrating their shifted quantiles and, independently, summing over rectangles and triangles in quantile space. The maximum absolute discrepancy was below 1.0 × 10⁻¹³. This is a floating point comparison.

The [rare-event calculation](check_rare.log) evaluates binomial distribution functions on their logarithmic scale. The table in the paper uses seven powers of two up to 131,072. Two Gauss–Laguerre grids compare the change of maximal covariance. In the first example the limiting prediction is 0.22231414, the two-term prediction at the final size is 0.22232663, and the calculation gives 0.22232663. Agreement at this size does not establish a sharper remainder. The second example crosses the endpoint and is outside the interior tilt assumption for the correction. It tests the first-order formula only.

Review the quantile bracketing for atomic laws, the passage from a one-sided transform to uniqueness, the density bound for the first quantile coordinate, the rare-event tail truncation in the correction and the linearization at the corner of the positive part. None of these proofs is formally verified.
