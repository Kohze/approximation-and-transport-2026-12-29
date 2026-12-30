# 57 · A logarithmic modulus for dimension and finite orbit counts

[Manuscript](Logarithmic-Modulus.pdf) · [LaTeX](Logarithmic-Modulus.tex)

The draft proposes an upper modulus of continuity on compact subintervals of the small positive parameter range. Together with [draft 56](https://github.com/Kohze/approximation-and-transport-2026-12-29/releases/tag/v1.34.0) this would give two-sided bounds on increments. The rates have different forms.

## Review priorities

1. Check the effective cost of joining a segment with extra clearance at a tighter threshold in Lemma 3. It uses [compact connections](https://github.com/Kohze/approximation-and-transport-2026-12-29/releases/tag/v1.30.0) and the uniform estimates on unusable runs of draft 56.
2. Check the single subdivision of the block lower triangular coordinate, the use of Bowen tracking within a parameter ball and the cost of recording interval placements in Lemma 4.
3. Check the choice of depth separately for each orbit and the passage to the stationary union in Corollary 5. The dimension correspondence uses [draft 53](https://github.com/Kohze/approximation-and-transport-2026-12-29/releases/tag/v1.31.0) and [draft 55](https://github.com/Kohze/approximation-and-transport-2026-12-29/releases/tag/v1.33.0).

Run `python scales.py` with assertions enabled to reproduce [scales.json](scales.json). [ClearanceScales.lean](../checks/ClearanceScales.lean) checks selected scalar implications.

Prepared with OpenAI Codex. The results, inputs and priority need independent review.