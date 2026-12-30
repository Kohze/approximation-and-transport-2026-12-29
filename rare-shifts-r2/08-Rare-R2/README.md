# 8 · Rare perturbations of quadratic transport recover the law of a summand

**Revision 2** · 30 December 2026

**Robin Gounder** (Vaionex Corporation) and **Samuel Schmidt** (Vaionex Corporation and Cornell University)

Correspondence · robin@vaionex.com

[Manuscript](Rare-Shifts.pdf) · [LaTeX](Rare-Shifts.tex) · [Earlier manuscript and notes](https://github.com/Kohze/approximation-and-transport-2026-12-29/tree/v1.42.0/08-Rare)

## What is new

- **Section 6, Theorem 9.** For standardized sums with a finite second moment, two amplitudes per sign suffice to test both big-O and little-o versions of a polynomial tail bound with a logarithmic factor. The measurements are differences of population squared transport costs. The necessity proof uses a restricted strip in the quantile triangle. The sufficiency proof first establishes a bound for one large summand and then uses a moment strictly above 2 + β for the other quantile. The assumed two-sided tail bound supplies this moment.
- **Section 6.4.** The scaled strip has a slowly decaying bias proportional to x(1 − log x). Two different powers β in the probabilities cancel the first bias while retaining the two amplitudes. Review the small interval near zero, the order of the normal tail approximation and the use of integrated indicator differences at discontinuities.
- **Section 7, Theorem 11.** To invert the averaging, use measurements at sample sizes close to n times the square of a scale factor. The adjacent observation intervals share endpoints. The inverse can use larger sample sizes than the one under study. The stability statement concerns normalized measurements. Error in the original costs can have a large multiplier.
- **Transport interpretation.** The tail condition is one component of the criterion in [Polynomial rates and exact costs](https://github.com/Kohze/polynomial-rates-exact-transport/releases/tag/v1.0.0). The separation of a central term from a convergent total additionally uses the two-contribution formula of [Cancellation across Wasserstein orders](https://github.com/Kohze/wasserstein-cancellation/releases/tag/v1.0.0) under the hypotheses of that preprint. The test and inversion for excess moments do not depend on either transport expansion.

## Reproduction

From this directory use Python 3.11 with assertions enabled, NumPy 1.26, SciPy 1.11 and mpmath 1.3.

```
python tail_test.py --out replay.json
python check_pairs.py
python check_rare.py
```

[New diagnostics](tail_test.py) · [Results](tail_test.json) · [Quantile pairs](check_pairs.py) · [Output](check_pairs.log) · [Fair signs](check_rare.py) · [Output](check_rare.log)

The new tests compute the first marginal at high working precision and check 240 rational identities at and around interval boundaries. On a discrete tail at powers of two the input is the ideal integrated tail, so this part tests the scale substitution and the inversion only. It does not evaluate transport costs of enormous sums. The earlier finite tests were rerun, including 3,000 finite-law comparisons. None of the numerical errors are certified.

[Lean source](../checks/RareTail.lean) · [Kernel replay](../checks/RareTail.log)

The formal checks cover the scalar ramp, the normalization identity, finite telescoping given the increments and the elementary last lower bound for a single large observation. The distributional representation, tail estimates, inversion in the limit and the transport applications remain written arguments.

## AI disclosure

OpenAI Codex helped compare the manuscripts, develop and revise the arguments, write and run computational tests and formalize the selected steps. Independent mathematical and bibliographic review is pending.
