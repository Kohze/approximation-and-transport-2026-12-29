# 67 · An entropy formula for the dimension cost of congruence restrictions

**Revision 2** · 30 December 2026 · [First version](https://github.com/Kohze/approximation-and-transport-2026-12-29/releases/tag/v1.46.0)

**Robin Gounder** (Vaionex Corporation) and **Samuel Schmidt** (Vaionex Corporation and Cornell University)

Correspondence · robin@vaionex.com

[Manuscript](Entropy-and-Congruences.pdf) · [LaTeX](Entropy-and-Congruences.tex)

## Proposed results and dependencies

The mean reciprocal threshold is fixed. At large common height the leading dimension difference is proportional to the entropy of the normalized reciprocal thresholds minus a quadratic expression in their single-prime marginals. The proof uses the pressure identification and uniform spectral gap of [draft 66](https://github.com/Kohze/approximation-and-transport-2026-12-29/releases/tag/v1.45.0). The sharp comparison with minimum relative entropy is independent of the dimension arguments.

The full finite-word estimates give continuity in the mean absolute difference of reciprocal thresholds. The application to point separation uses [draft 38](https://github.com/Kohze/approximation-and-transport-2026-12-29/blob/v1.42.0/sparse-primes/38-SparsePrimes/Sparse-Primes.pdf). The relative packing bound is proved directly. It shows why no countable list of fixed sparse tests suffices and sharpens the packing conclusion for subsets of the all-prime and weighted levels in [draft 1](https://github.com/Kohze/approximation-and-transport-2026-12-29/blob/v1.42.0/01-Mixed/Exact-Mixed.pdf) and the prime-grid levels of [draft 9](https://github.com/Kohze/approximation-and-transport-2026-12-29/blob/v1.42.0/09-Counts/Prime-Grids.pdf). The local dimension average further uses the scalar interval, increment and prefix estimates in [draft 64](https://github.com/Kohze/approximation-and-transport-2026-12-29/releases/tag/v1.43.0). Its application at integer heights uses the uniform power remainder in [draft 65](https://github.com/Kohze/approximation-and-transport-2026-12-29/releases/tag/v1.44.0). For perturbations on this smaller scale even the sign can change.

The two formulas for distances between equality profiles and the bounded comparison with Gál matrices are proved directly. The limiting ratios for squarefree supports use the one-exponent theorem of [Which weighted Gál sums determine a prime distribution?](https://github.com/Kohze/weighted-gal-sums-prime-distributions/releases/tag/v1.0.0).

## New in this revision

Theorem 15 treats a varying overlap exponent for the two equality profiles. On squarefree supports the transition from the ordinary factor to the factor 4^s is governed by (1 − 2a) log log N. The moving weights are compared with fixed ones after localizing the prime range. The proof uses the fixed-weight theorem cited above. For normalized sums the fibre estimate requires positivity of the middle product matrix and a separate argument for repeating smaller supports.

Proposition 16 gives a sharper comparison for spectral extrema alone, conditional on the weighted cube and tensor product theorem in [Sharp Airy corrections for cube spectra and extremal Gál matrices](https://github.com/Kohze/airy-corrections-gal-matrices/releases/tag/v1.0.0). The common leading terms cancel after scaling the penalty by c. The remaining constant is an absolutely convergent sum of local logarithmic differences. Check the support entropy after this scaling and the distinction between an estimate of a difference and two separate divergent series. The new results are independent of the proofs about dimension.

## Review priorities

1. Check the operator ordering and the two column classes. The ending state fixes the class at the preceding digit without knowing that digit. In the full series the saving on a long arm initially controls only one of the two matrix sums.
2. Check the exact cancellation at spectral parameter one, the subtraction of the unrestricted pole and the averaging of the reduced numerator conditional on the denominator.
3. Check both the unrestricted simplex calculation, related to the cited Potts model, and the stronger inequality at a root whose branch masses are at most one half. Only the tree at two allows nonuniform equality in this latter step.
4. Check the passage to upper semicontinuous thresholds. A change on a null set can prescribe different exact values even where dimension is unchanged.
5. Check the subtraction of the two word lengths, the common derivative factor and the sign of the logarithmic term after cancellation of the mean. The local sign theorem requires a shrinking scale specified in the text.

## Reproduction

Use Python 3.11 with assertions enabled in this folder. The first calculation takes substantially longer than the default small run.

```
python transfer.py --out transfer-replay.json
python shells.py --full --workers 4 --out shells-replay.json
python crossings.py --full --workers 4 --out crossings-replay.json
python energy.py --full --out energy-replay.json
```

- [Spectral transfer](transfer.py) and [results](transfer.json) use NumPy 1.26. The two projection inequalities were checked on every nonempty support in a four-prime cube at three overlap exponents, giving 196,605 cases. Five profile comparisons use 22,044 primes each at both endpoints. Floating point tests leave the asymptotic arguments for review.
- [Projective pairs](shells.py) and [results](shells.json) cover 1,415,849,796 samples in the enumerations and 1,534 exact correlation comparisons.
- [Full word series](crossings.py) and [results](crossings.json) cover 4,848,750 combinations of words and starting states at six moduli.
- [Root and distance identities](energy.py) and [results](energy.json) include 7,505 matrix weights, 1,326 diagonal pairs and 147 midpoint profiles. The program compares rational coefficients of logarithms.

[Prime energy algebra](../checks/PrimeEnergy.lean) · [Replay](../checks/PrimeEnergy.log) · [Supporting line and extremal pair](../checks/CuspResponse.lean) · [Replay](../checks/CuspResponse.log)

## AI disclosure

OpenAI Codex helped develop and write the arguments, compare the companion manuscripts, prepare the programs and formalize selected steps. The finite computations and Lean checks have the limited scope above. The dimension arguments, general entropy inequality, companion results and novelty await independent review.
