# 65 · Analytic rigidity and exact cusps at large Lagrange values

**Robin Gounder** (Vaionex Corporation) and **Samuel Schmidt** (Vaionex Corporation and Cornell University)

Correspondence · robin@vaionex.com

[Manuscript](Cusp-Limits.pdf) · [LaTeX](Cusp-Limits.tex) · [Inputs from draft 64](https://github.com/Kohze/approximation-and-transport-2026-12-29/releases/tag/v1.43.0)

## Proposed results

The paper concerns the dimension D(T) of numbers with Lagrange value at most T. Both increments, divided by h raised to D(T), have a common limiting coefficient at each sufficiently large real T. The coefficient is positive exactly at integers. There is a uniform power saving at integers. At a fixed integer N the largest increment in the band of length one is asymptotically attained at its left end. Theorem 18 gives the whole moving profile.

The main arithmetic result concerns critical Hausdorff measure on a specific one-sided continued fraction set. Almost every point there attains the upper determinant bound simultaneously for every rational projective transformation. Positive-measure return under a nonconstant real analytic map forces an integral projective unit. The paper does not deduce a dimension drop from a null intersection.

## Review priorities

1. Section 2 states the dependence on [draft 64](https://github.com/Kohze/approximation-and-transport-2026-12-29/releases/tag/v1.43.0). Check the input spectral estimates, Hausdorff normalization and uniform increment law there.
2. Check the cylinder oscillation argument and the treatment of every modulus in Section 3. The known single-matrix ratio spectrum is due to [Erazo and Moreira](https://arxiv.org/abs/2606.22229).
3. In Section 4 check compactness in measure of the sets of possible continuations, the displacement argument using porosity, and the normalization of the cubic term.
4. In Sections 5 and 6 check the logarithmic word lengths in the high-frequency estimate and the two marked blocks in the renewal formula. In particular the two positions can lie in the same block.
5. In Sections 7–10 check the factor of two, the integration in logarithmic scale, the uniform error for complementary cylinders and the separate argument for intervals missing the integer.

## Reproduction

Run under Python 3.11 with assertions enabled. These programs use the standard library. The largest run takes substantially longer than the examples without the full flag.

```
python congruence.py --full --out congruence-replay.json
python terminal.py --full --workers 6 --out terminal-replay.json
python two_blocks.py --full --out two-blocks-replay.json
python integral.py --out integral-replay.json
```

| Computation | Archived outcome |
|---|---|
| [Congruences](congruence.py) | [37,321,583 primitive columns for moduli 2–512 and 1,705,184 primitive nonsingular matrices](congruence.json) |
| [Terminal word and crossing tests](terminal.py) | [5,312,129 words and 60,358,407 parameter states](terminal.json) |
| [Two marked blocks](two_blocks.py) | [1,860,500 identities with 438,024 nonzero common-block terms](two_blocks.json) |
| [Limiting integral](integral.py) | [Partial rectangle sums](integral.json) through digit 262,144, using floating point arithmetic |

[Lean source](../checks/CuspAlgebra.lean) · [Fresh kernel replay](../checks/CuspAlgebra.log)

## AI disclosure

OpenAI Codex helped develop and write the arguments and prepare the computational and formal checks. The Lean module checks the algebra of the transformed approximation error, the cubic Taylor coefficients and a special case of the centralizer calculation. The limiting statements, analytic proofs and novelty require independent review.
