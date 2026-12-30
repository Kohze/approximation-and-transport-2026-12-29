# 51 · Fine variation of the dimension of badly approximable sets near zero

[Manuscript](Resolution.pdf) · [LaTeX](Resolution.tex)

The draft quantifies the variation in Hausdorff and packing dimension as the fixed constant increases by a small amount. It uses a growing number of intervals in the conditioning argument from [draft 50](https://github.com/Kohze/approximation-and-transport-2026-12-29/releases/tag/v1.28.0). Its error bound is positive at each fixed parameter. This leaves the continuity question discussed by [Simmons](https://arxiv.org/abs/1509.03885) unresolved.

## Review priorities

1. Check the estimate for a marked hit in a thin strip and the passage to the conditional log cost in Lemma 4, particularly the planar determinant bound.
2. Check the linear dependence on observation length in Lemma 6, including the cost of perturbing a long conditioned past.
3. Check how the maximum over preceding times is iterated with both starting indices fixed, and the local dimension comparison with strict slack.

Run `python resolution.py` with assertions enabled to reproduce [resolution.json](resolution.json). The tests exercise weighted Boolean expansions, bounds on interval growth and exact finite probability ratios for exclusions around reduced rational points. [Resolution.lean](../checks/Resolution.lean) checks selected scalar implications.

Prepared with OpenAI Codex. The results, inputs and priority need independent review.