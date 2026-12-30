# 55 · Joint Lagrange spectra across norms and directional lower bounds

[Manuscript](Norm-Profiles.pdf) · [LaTeX](Norm-Profiles.tex)

The draft tests the limiting products of the same matrix across norm pairs. The proposed criterion for compact families includes a two-norm ratio test and a three-norm example where pairwise feasibility is insufficient. A separate theorem covers bounded positive lower semicontinuous directional data in a small range, with upper and lower bounds on dimension.

**Literature note for draft 54.** [Wei and Yang](https://arxiv.org/abs/2612.44598v1) already prove a Hall ray and a dimension bound tending to full dimension for weighted simultaneous approximation at each fixed norm. Their preprint was missing from draft 54. This work studies the unweighted joint profile of one matrix across norms.

## Review priorities

1. Check the inverse formula for ellipsoidal tests in Proposition 4, including infinite values of the directional function.
2. Check the changes to the uniform boundary estimate and entropy argument of [draft 53](https://github.com/Kohze/approximation-and-transport-2026-12-29/releases/tag/v1.31.0) in Proposition 6.
3. Check how the isolated-vector construction in [draft 54](https://github.com/Kohze/approximation-and-transport-2026-12-29/releases/tag/v1.32.0) works with varying positive radii and the common time estimates from [draft 52](https://github.com/Kohze/approximation-and-transport-2026-12-29/releases/tag/v1.30.0).
4. In Theorem 7, check that the directions chosen for insertion give exactly the prescribed extremal directions at every norm.

Run `python profiles.py` with assertions enabled to reproduce [profiles.json](profiles.json). [NormProfile.lean](../checks/NormProfile.lean) checks algebraic consequences of compatibility and attainment.

Prepared with OpenAI Codex. The results, inputs and priority need independent review.