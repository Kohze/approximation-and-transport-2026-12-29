# 49 · Rank corrections to the Hausdorff gauge for rational avoidance

[Manuscript](Rank-Volumes.pdf) · [LaTeX](Rank-Volumes.tex)

The proposed test uses a polynomial in the volume parameter for a system of m linear forms in n variables, with m+n at least three. In the example of inverse square-root decay the correction adds a strictly positive power of the logarithm to the critical gauge. The paper gives a limiting integral for that power. Its numerical value is not evaluated here.

## Review priorities

1. Check the independent tuple bound at full rank. For smaller ranks check the invariant measure on each stratum in Section 4, including preservation of primitivity within a section.
2. Check the proof of exponential convergence of the increments in Section 5. The Haar calculation uses a finite number of separated intervals before interpolating at exponentially small parameters.
3. The final Hausdorff measure conclusion uses [draft 47, Theorem 1](https://github.com/Kohze/approximation-and-transport-2026-12-29/releases/tag/v1.25.0). Compare [draft 48](https://github.com/Kohze/approximation-and-transport-2026-12-29/releases/tag/v1.26.0) for the different correction in lattice dimension two.

Run `python ranks.py` with assertions enabled to reproduce [ranks.json](ranks.json). It checks exact subset identities, plane contributions and polynomial interpolation. [RankVolumes.lean](../checks/RankVolumes.lean) checks selected scalar implications.

Prepared with OpenAI Codex. The results, inputs and priority need independent review.