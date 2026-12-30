# 38 · Sparse prime sets determine almost every real number up to rational affine maps

[Manuscript](Sparse-Primes.pdf) · [LaTeX](Sparse-Primes.tex)

A proposed rigidity theorem for mixed approximation exponents over infinite sets of primes. One binary threshold over arbitrarily sparse sets distinguishes the rational affine orbit of almost every reference number among all irrationals. A second theorem prescribes the orders of a typical countable sequence independently on one sparse support.

This paper can be read independently. For a finite prime list the earlier setting is described by [Bugeaud, Haynes and Velani](https://arxiv.org/abs/0909.3923). Compare [the single-prime result](https://github.com/Kohze/bhv-direct/releases/tag/v1.0.0) and [draft 01](https://github.com/Kohze/approximation-and-transport-2026-12-29/releases/tag/v1.0.0) for weights tending to zero.

## Review priorities

1. The exceptional set is chosen before the competitors. Check Section 3 with exponent 0.9999, especially repeated prime factors, the contribution from earlier selected primes, and the small power margin in the dyadic sum.
2. Check the two consecutive rational relations in Section 4. Only the reference point needs an ordinary approximation bound. The exponential sum input is the classical [estimate via Vaughan's identity](https://jordanbell.info/LaTeX/mathematics/vinogradov-estimate/).
3. In Section 5 every multiple of the selected prime must be tested. The largest selected prime dividing a denominator accounts for all earlier factors.
4. Section 6 assumes a typical sequence in product measure. Its [Duffin–Schaeffer input](https://arxiv.org/abs/1907.04593) is used only there. The result holds simultaneously for uncountably many weights after choosing the partition.

Run `python sparse.py` with assertions enabled to reproduce [sparse.json](sparse.json). [SparsePrime.lean](../checks/SparsePrime.lean) checks selected numerical and algebraic steps. The small power savings cannot be evaluated from the finite checks.

Prepared with OpenAI Codex. Both proofs and novelty require independent review.
