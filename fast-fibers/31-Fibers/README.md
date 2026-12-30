# 31 · The dimension of weighted singular two-by-two matrices

[Manuscript](Fast-Fibers.pdf) · [LaTeX](Fast-Fibers.tex)

This draft gives a proposed exact dimension for all weighted two-by-two matrices and for two-row matrices when the largest weights sum to at least one. It combines a count in a single coordinate with the upper estimate of [draft 29](https://github.com/Kohze/approximation-and-transport-2026-12-29/releases/tag/v1.7.0). Deleting the fastest entry gives a projection of full Hausdorff dimension.

## Review priorities

1. The proof uses the short-vector transition in [draft 28](https://github.com/Kohze/approximation-and-transport-2026-12-29/releases/tag/v1.6.0) and an additional diagonal rescaling. Check the rank-one renewal argument with the largest of the auxiliary weights on the second positive coordinate.
2. Check the dual counting lattice on the constrained slab. The first critical rank is the number of columns. At the next rank, contraction with the specified vector must preserve integrality, and the zero-contraction case needs the full determinant factor.
3. In the fiber count, a candidate parameter must be compared to one reference center in its interval. Precision in all remaining entries runs to the final tile. Check the reset of first-coordinate widths and the cancellation of the last-time term.
4. The proof of the dimension upper bound is in draft 29. The range includes equality of the sum of the two largest weights to one. The argument does not assert an exact dimension for all larger sizes.

Run `python fibers.py` with assertions enabled to reproduce [fibers.json](fibers.json). These integer tests check diagonal exponents, critical projection terms and subdivision identities. [FastFibers.lean](../checks/FastFibers.lean) checks selected scalar inequalities.

Prepared with OpenAI Codex. The written proofs and priority require independent review.
