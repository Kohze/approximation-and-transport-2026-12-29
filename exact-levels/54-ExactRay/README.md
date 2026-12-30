# 54 · Exact levels and directions in matrix Lagrange spectra

[Manuscript](Exact-Levels.pdf) · [LaTeX](Exact-Levels.tex)

The draft proposes an exact dimension result for each sufficiently small positive approximation constant, in arbitrary matrix sizes and fixed norms. In the case of simultaneous approximation this addresses the small-constant part of [Ward's Question 2](https://arxiv.org/abs/2609.05311v2). See also [Kleinbock on density](https://arxiv.org/abs/2608.30735v3) and [Cheung, Wang and Zhang on the Hall ray for two-vectors](https://arxiv.org/abs/2609.23464v2).

## Dependencies and review priorities

1. Check the compact connections in [draft 52](https://github.com/Kohze/approximation-and-transport-2026-12-29/releases/tag/v1.30.0) and the good segments and continuity argument in [draft 53](https://github.com/Kohze/approximation-and-transport-2026-12-29/releases/tag/v1.31.0).
2. In Proposition 3 check the Haar law on projected lattices, the geometric summation over the finite central interval and restoration of the prescribed vector after extending the two ends of the orbit.
3. Check how the perturbations near the middle of prescribed segments compare with the shrinking excess over the target. For the upper restriction on directions, use balanced times of arbitrary approximations converging to the liminf.
4. Verify the common time schedule and the separation argument at intermediate scales. The lengths of the rare steps need to be negligible relative to the cumulative ordinary time.

Run `python levels.py` with assertions enabled and SymPy installed (tested with 1.14.0) to reproduce [levels.json](levels.json). The script checks bounded quadratic tails, exact block corrections and insertion schedules. [ExactRay.lean](../checks/ExactRay.lean) checks selected scalar implications.

Prepared with OpenAI Codex. The results, inputs and priority need independent review.