# 39 · Mixed exponents on the full prime weight cube and the largest extension of a profile

[Manuscript](Maximal-Profiles.pdf) · [LaTeX](Maximal-Profiles.tex)

A proposed largest extension formula for all profiles on prime weights tending to zero. At ordinary order t, every realizable profile attaining t+1 on all infinite prime sets has Hausdorff dimension 1/(1+t) and packing dimension one. This gives a positive-dimensional exception to the rigidity in draft 38. A continuum of bounded-weight profiles can agree on the indicator of every prime subset. Compare [draft 01](https://github.com/Kohze/approximation-and-transport-2026-12-29/releases/tag/v1.0.0) for prime weights tending to zero and [draft 38](https://github.com/Kohze/approximation-and-transport-2026-12-29/releases/tag/v1.16.0) for almost sure rigidity.

## Review priorities

1. Check the deletion of slopes and the residual prime coefficient in the proof of the largest extension.
2. Check the finite-prime determinant estimate in Section 4, including the term from the next generation. The proof uses one denominator per level. Its entire support is specified before the scales are chosen.
3. The extension to the uncountable cube uses a common set of full measure for all finite lists and a uniform bound on the rounding error in the sum norm.
4. The example uses two real levels of positive weight in addition to zero. Indicator weights alone do not detect the distinction.

Run `python profiles.py` with assertions enabled to reproduce [profiles.json](profiles.json). [MaximalProfile.lean](../checks/MaximalProfile.lean) checks selected scalar steps.

Prepared with OpenAI Codex. The results, proofs and originality need independent review.
