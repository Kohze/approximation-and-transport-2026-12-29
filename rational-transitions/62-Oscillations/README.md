# 62 · Rational transitions in the dimension of badly approximable sets

[Manuscript](Rational-Transitions.pdf) · [LaTeX](Rational-Transitions.tex)

A proposed uniform fourth-order dimension expansion for fixed approximation products and exact large Lagrange values. It includes a phase correction with jumps at every rational in the limit, explicit continuous profiles at scale 1/N and a logarithmic cusp in each rational profile.

The dimension is for eventual product avoidance. A fixed bound on continued fraction digits gives a different expansion. The exact level application uses [Moreira and Silva Villamil, Theorem 1.1](https://arxiv.org/abs/2309.14646) on the interior of the Lagrange spectrum. The manuscript derives the required continued fraction identities and reproduces the scalar second-order formula of [draft 50](https://github.com/Kohze/approximation-and-transport-2026-12-29/releases/tag/v1.28.0) by a separate argument.

## Review priorities

1. Check the single-digit price against the signed analytic functional. The auxiliary weight can exceed one. The measure used for probabilities is always the positive measure for the full alphabet through N.
2. Check the interval estimates with both endpoint conventions in Section 5, in particular the replacement of the omitted tail by a short interval. The discrepancy series are used on bounded variation tests.
3. Check the finite-window pressure argument, the triple-event error and the contribution from neighbouring pairs. Dropping this last adjustment changes the fourth-order answer.
4. Check the midpoint convention, the two expansions of every rational on the circle, and the order of limits at the logarithmic cusps.

## Reproduction

Run in this directory with Python, assertions enabled, NumPy 1.26.4, SciPy 1.11.1 and mpmath 1.3.0.

```
python cutoffs.py 0
python cutoffs.py 1
python profiles.py
```

These regenerate sample0.json, sample1.json and profiles.json. Floating point results can vary across platforms. The direct computation of the conformal law and single-hit cost does not evaluate the survivor dimension. The arithmetic comparison uses separate reduced fraction sums. The two computations of the cost share an approximation to the conformal law. [ProductOscillations.lean](../checks/ProductOscillations.lean) checks selected algebraic steps. The analytic estimates and dimension calculation have no full formal verification.

Prepared with OpenAI Codex. The results and their priority require independent review.
