# 35 · Exponential covers and the dimension of exact prescriptions on prime grids

[Manuscript](Cover-Rates.pdf) · [LaTeX](Cover-Rates.tex)

A proposed answer to the smaller-family question of draft 16. For exponential covering base R greater than 64 the Hausdorff dimension is (R−2)/(2R−2) and the packing dimension is one. Every such base occurs. Below 13/5 there are no realizations. The interval from 13/5 to 64 is left open. The additional compact coordinates may be correlated. The theorem concerns exact emptiness prescriptions, without full counts on the complement.

## Review priorities

1. Check the use of common prime factors on each compact piece and the exponent from counting whole histories. The score criterion and switching method come from [drafts 15 and 16](https://github.com/Kohze/approximation-and-transport-2026-12-29/releases/tag/v1.1.0).
2. In Section 4 check the logarithmic cutoff at one fifth of the next scale, especially the zero multiple in the Fourier estimate. The second range uses the constant-interval modular hyperbola bound in [Shparlinski, Theorem 13](https://arxiv.org/abs/1103.2879). The numerator at the forced denominator must be reduced for the modular inverse.
3. Check that the entire covering block uses consecutive slots. In the compact example start the avoidance procedure late and choose the prefactor afterwards.

Run `python rates.py` with assertions enabled to reproduce [rates.json](rates.json). The script compares a direct residue test against modular inversion and checks the history and cell inequalities. [CoverRates.lean](../checks/CoverRates.lean) covers selected real inequalities.

Prepared with OpenAI Codex. The full proofs, dependencies and priority need independent review.
