# 29 · Escape of mass for weighted matrices by a middle-rank height estimate

[Manuscript](Middle-Rank.pdf) · [LaTeX](Middle-Rank.tex)

This draft proposes a finite-time upper bound for rectangular weighted matrix trajectories with arbitrary initial lattice. Together with [draft 28](https://github.com/Kohze/approximation-and-transport-2026-12-29/releases/tag/v1.6.0) it gives matching dimensions for singular matrices when either weight list is constant, including under arbitrarily slow divergence.

## Review priorities

1. The height sums run over vectors within a fixed cutoff. Check the anisotropic reciprocal factors for old vectors and the bound for new vectors at the moment of entry. The sums can be large on a compact set of lattices.
2. Check both parts of the middle-rank argument. A fixed plane uses an inverse determinant moment with truncation. Competition of distinct rational planes uses the intersection and sum, whose heights are controlled sublinearly.
3. Check the order of the drift constants, the independent increments and the passage to rectangles. The proof compares shortest lengths at nearby parameters and evaluates the drift function only at the partial sums.
4. The upper bound is proved here. The exact dimension corollary requires the separate lower-bound construction of draft 28. For weights varying on both sides, the two estimates need not agree.

Run `python drift.py` with assertions enabled in this directory to reproduce [drift.json](drift.json). The script uses integer Gram matrices, rational comparisons for dimension bounds and numerical tests of the one-row integral. [MiddleRank.lean](../checks/MiddleRank.lean) checks selected scalar steps of the argument.

Prepared with OpenAI Codex. The full proofs and priority require independent review.
