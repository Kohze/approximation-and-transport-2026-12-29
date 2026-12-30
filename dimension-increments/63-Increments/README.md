# 63 · Typical increments and rational spikes in the dimension at large Lagrange values

[Manuscript](Dimension-Increments.pdf) · [LaTeX](Dimension-Increments.tex)

A proposed fifth-order logarithmic refinement of draft 62. The paper derives different laws for typical and large increments of the normalized remainder, including a Gaussian law after recovering a rational denominator, a second term for positive change and an arithmetic formula for correlations.

## Dependencies and review priorities

This draft relies on the continued fraction estimates and pressure comparison in [draft 62](https://github.com/Kohze/approximation-and-transport-2026-12-29/releases/tag/v1.40.0). The exact level application uses the dimension results of [Moreira](https://annals.math.princeton.edu/wp-content/uploads/annals-v188-n1-p03-p.pdf) and [Moreira and Silva Villamil](https://arxiv.org/abs/2309.14646).

1. The increment is taken after subtracting the zeta model and rescaling in one integer band. Review the periodic extension, step regimes and spatial averaging. The original dimension is increasing for large cutoffs.
2. Check the derivative bound on denominator blocks and the passage to powers of the merged profiles. Contributions sharing a rational centre must be combined before taking a power.
3. Check the sampling law in Section 5, particularly the change from grid size to reduced denominator in the Gaussian normalization. Section 6 needs estimates on the full middle range to obtain its logarithmic correction.
4. Check the replacements in Sections 7–9. The added short segments must be centred before summing over word lengths. The signed auxiliary digit weight is distinct from the positive reference probability.
5. The tent envelope in Section 10 uses a supremum. The limiting total atom weight diverges even though the jumps are square summable.

## Reproduction

Run in this directory with assertions enabled, NumPy 1.26.4, python-flint 0.9.0 and mpmath 1.3.0.

```
python energy.py
python sweep.py
python harmonic.py
```

These regenerate energy.json, sweep.json and harmonic.json. The energy comparison uses exact rational integration of finite profiles and a floating point Fourier truncation. The sweep integrates a finite unsmoothed series, and its largest tested step exponent still gives a share around 0.79 compared with the limiting prediction of 0.25. The two-term expression gives about 0.55 there. The transfer test uses ball arithmetic without a proof of the truncation bound. None of the three tests directly samples the dimension. Floating point outputs can vary across platforms.

[DimensionIncrements.lean](../checks/DimensionIncrements.lean) checks selected algebraic identities. The analytic proofs, the inputs from the companion manuscript and novelty require independent review.

Prepared with OpenAI Codex.
