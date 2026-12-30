# 42 · Liminf sets in simultaneous approximation above the Dirichlet threshold

[Manuscript](Liminf-Sets.pdf) · [LaTeX](Liminf-Sets.tex)

Every sufficiently late approximation must use an allowed denominator. The proposed Hausdorff dimension (n+ν)/τ and packing dimension n hold for every τ > 1+1/n, where ν is the exponent of convergence of the allowed denominators. Compare [Adiceam, Theorem 1](https://www.numdam.org/item/JTNB_2016__28_2_461_0/) for τ > 2+1/n. Theorem 2 gives the additional Hausdorff measure and normalized error results. The endpoint τ = 1+1/n is excluded.

## Review priorities

1. Check the treatment of unreduced pairs on both sides of the measure test. A nonzero vector determinant can have several zero coordinates.
2. In Sections 3 and 4 check that pruning is uniform in the number of scales, and that the constants in the final mass estimate are uniform in the generation.
3. In Section 5 the scale law is independent of the selected parent. Check the summable estimate after conditioning, including the minimum of the two bounds from the next generation.

Run `python liminf.py` with assertions enabled to reproduce [liminf.json](liminf.json). The script tests determinant counts, primitive grid counts and the two-scale comparison. [LiminfSets.lean](../checks/LiminfSets.lean) checks selected scalar steps.

Prepared with OpenAI Codex. The results and their priority need independent review.