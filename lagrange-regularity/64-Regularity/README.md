# 64 · Absolute continuity and integer cusps of the Lagrange dimension function

**Robin Gounder** (Vaionex Corporation) and **Samuel Schmidt** (Vaionex Corporation and Cornell University)

Correspondence · robin@vaionex.com

[Manuscript](Lagrange-Regularity.pdf) · [LaTeX](Lagrange-Regularity.tex)

## Proposed results

The variable is the upper cutoff on the Lagrange value of a real number. The dimension in the paper measures the set of numbers satisfying the cutoff. The same dimension occurs at exact levels on a terminal ray by [Moreira and Silva Villamil, Theorem 1.1](https://arxiv.org/abs/2309.14646).

- Sections 2–8 derive a common bound for the convolution densities. This gives absolute continuity and integrability of the derivative on the band from N to N+1 up to an exponent growing linearly in N.
- Sections 9–10 treat all sufficiently high bands with a common exceptional set of phases of Hausdorff dimension strictly below one. A uniform increment formula applies even at exceptional phases. It reduces each one-sided derivative to the corresponding density of a convolution of Hausdorff measures. Outside the exceptional set the paper gives a rate for secants of arbitrary length through the phase.
- Sections 11–12 match the two sides at each large integer. The integer cusp yields a necessary integrability bound. The optimal coefficient in the linear integrability threshold remains open.
- Sections 13–15 examine the derivative after subtraction of a smooth model. At each fixed power above one the rescaled error concentrates on rational phases. At the first power the limit is diffuse. The paper describes how averaging the derivative over short intervals changes the law.

[Draft 62](https://github.com/Kohze/approximation-and-transport-2026-12-29/releases/tag/v1.40.0) studies rational transition profiles. [Draft 63](https://github.com/Kohze/approximation-and-transport-2026-12-29/releases/tag/v1.41.0) studies increments of the normalized remainder. The present arguments do not assume those manuscripts. At a band boundary the new secant convention averages the periodically extended derivative error.

## Review priorities

1. Check exponential summability of reciprocal coefficients and the scalar pole argument. Verify that both endpoint conventions give the same limiting measures at integers.
2. Check the incoming tail formula in Section 6 and the comparison of the two tests in Section 9. For short distances two exterior variables are constrained. For long distances a reversed prefix cylinder must contain a specified point.
3. Check uniform cancellation with the finite crossing test and the total variation bound on the entire parameter ray. In particular the derivative formula requires a pointwise series on the diagonal.
4. Check the geometry of the two unequal post-digits, the denominator interval estimate and the cancellation of boundary terms between two word lengths.
5. Check uniformity of the density approximations before substituting the phase for the parameter. At the first moment the stopping rule and the subtraction of the mean are both essential.

## Reproduction

Run from this directory with Python 3.11 and assertions enabled. Use a separate output path when comparing against the archived data.

```
python language.py
python language.py --full --workers 6 --out language-rerun.json
python arms.py --out arms-rerun.json
python boundary.py --full --workers 6 --out boundary-rerun.json
python profiles.py --limit 16 --out profiles-rerun.json
python profiles.py --limit 48 --out profiles48-rerun.json
python profiles.py --limit 96 --out profiles96-rerun.json
python profiles.py --limit 128 --out profiles128-rerun.json
```

[Language tests](language.py) enumerate selected full word lengths over small alphabets. Each word is checked at the thresholds where the relevant finite tests change. The [full run](language.json) covered 5,312,129 words and 94,983,100 parameter states. [Boundary tests](boundary.py) evaluated the rational threshold identity and compared the boundary rules on [2,077,441 words](boundary.json). [Arm tests](arms.py) compare the two endpoint rules and check necessary conditions for their disagreements. [Profile tests](profiles.py) use complete residue grids with inclusion-exclusion as a check on direct sums of fractions. The integrated squares are calculated twice, by piecewise integration and a four-interval formula.

The table compares the integrated square of the aggregated profiles with the sum of the squares computed separately for each ordered pair. All entries use the inclusive denominator cutoff. The normalized limiting law also includes the factor A².

| Cutoff | Ordered pairs | Phases | Grouped | Separate |
|---:|---:|---:|---:|---:|
| [16](profiles.json) | 6,400 | 2,140 | 12.657443 | 7.408353 |
| [48](profiles48.json) | 506,944 | 184,296 | 13.205247 | 7.449599 |
| [96](profiles96.json) | 7,873,636 | 2,718,132 | 13.338603 | 7.454430 |
| [128](profiles128.json) | 25,220,484 | 8,976,256 | 13.369965 | 7.455232 |

[Arm results](arms.json) · [Profile results](profiles.json) · [Arm identities](../checks/LagrangeArms.lean) · [Arm replay](../checks/LagrangeArms.log) · [Boundary identities and two-site bound](../checks/BoundaryKernel.lean) · [Boundary replay](../checks/BoundaryKernel.log)

## AI disclosure and scope

OpenAI Codex helped develop the arguments, write the manuscript, prepare the programs and formalize selected continued fraction identities. The Lean replay checks those identities. The finite computations do not establish the analytic estimates, the infinite limits or novelty. Independent mathematical and bibliographic review is pending.
