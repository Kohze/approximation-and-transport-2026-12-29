# 50 · Higher-order dimension asymptotics for badly approximable matrices at a fixed constant

[Manuscript](Fixed-Constant.pdf) · [LaTeX](Fixed-Constant.tex)

The draft proposes matching expansions for the Hausdorff and packing dimension deficit of matrices satisfying a product lower bound outside finitely many integer pairs. Its linear coefficient agrees with [Simmons, Theorem 1.3](https://arxiv.org/abs/1509.03885). The claims concern asymptotics near zero. They do not give the full dimension function or prove continuity at positive parameters.

## Review priorities

1. Lemma 3 uses the Haar calculations of [draft 49](https://github.com/Kohze/approximation-and-transport-2026-12-29/releases/tag/v1.27.0) and [draft 48](https://github.com/Kohze/approximation-and-transport-2026-12-29/releases/tag/v1.26.0). Check the extension to general norms and the normalization of time and volume.
2. Proposition 4 takes a fixed threshold through an arbitrarily long history. Check the uniform choice of constants in the short-vector estimate and how conditioning changes the bounds in the interval expansion.
3. For the lower dimension bound, check the use of strictly stronger avoidance in the compact lattice set, the local coordinate projections in Lemma 8, and concatenation with variable stopping lengths.

Run `python fixed.py` with assertions enabled to reproduce [fixed.json](fixed.json). The finite tests use exact arithmetic. [FixedConstant.lean](../checks/FixedConstant.lean) checks selected scalar implications.

Prepared with OpenAI Codex. The results, inputs and priority need independent review.