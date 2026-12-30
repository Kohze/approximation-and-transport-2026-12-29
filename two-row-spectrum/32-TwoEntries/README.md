# 32 · Weighted singular matrices with two rows or two columns

[Manuscript](Two-Row-Spectrum.pdf) · [LaTeX](Two-Row-Spectrum.tex)

For all weights with two rows or two columns, this draft proposes an exact dimension formula involving the two largest expansion speeds. When the largest speed falls below one the second speed enters the loss. The proof includes arbitrarily slow divergence.

## Review priorities

1. The setting has at least two rows and two columns. The upper bound uses [draft 29](https://github.com/Kohze/approximation-and-transport-2026-12-29/releases/tag/v1.7.0). The construction uses [draft 28](https://github.com/Kohze/approximation-and-transport-2026-12-29/releases/tag/v1.6.0) and [draft 31](https://github.com/Kohze/approximation-and-transport-2026-12-29/releases/tag/v1.9.0).
2. In the new range the counting lattice is unimodular. Check the critical exterior degree and the dependence of constants on the auxiliary exponent.
3. When the fastest entries share a row, check that the successive choices of vector impose distinct strip directions and that grouping paths preserves the old ratio. Compare with the column case, where both rows independently restrict their own entry.
4. The proof of the upper bound uses the second speed for ordinary subdivision. Ties are allowed.

Run `python entries.py` with assertions enabled to reproduce [entries.json](entries.json). These integer and rational checks cover strip intersections and covering arithmetic. [TwoEntries.lean](../checks/TwoEntries.lean) checks selected scalar steps.

Prepared with OpenAI Codex. The complete proof and novelty need independent review.
