# 60 · Equilibrium states and the K-property for badly approximable systems

[Manuscript](Equilibrium-States.pdf) · [LaTeX](Equilibrium-States.tex)

A proposed uniqueness and completely positive entropy theorem for equilibrium states of the time-one map on compact lattice survivors at small thresholds. The argument allows small-oscillation Hölder potentials on finite products and depends on companion drafts 52, 53, 55, 56, 58 and 59. The Hölder constant can be arbitrarily large. The allowed range depends on the exponent, product size and bounds for the shapes.

## Review priorities

1. Check the uniform choice of compact regions and the order in which the oscillation and threshold bounds are fixed. The compact connection theorem in [draft 52](https://github.com/Kohze/approximation-and-transport-2026-12-29/releases/tag/v1.30.0) is essential.
2. Check the upper count in the presence of joint restrictions and its dependence on the entrance duration. Only compact targets are used. See [the clarification to draft 58](https://github.com/Kohze/approximation-and-transport-2026-12-29/blob/2e782ea5f8702a2c2e37ddab922747cce4752aec/notes/draft-58-targets.md).
3. Check preservation of the summed weight under continuation, binning and separation, including when a Hölder potential couples different coordinates.
4. Check the terminal reserve in Proposition 5, the passage from a conditional cover to a pressure contradiction and the prefix and suffix tests in Section 7.
5. Check the relative joining on the square, where the permissible oscillation must be reduced again.

Run `python pressure.py` with assertions enabled to reproduce [pressure.json](pressure.json). [CompactPressure.lean](../checks/CompactPressure.lean) checks selected scalar implications. These are auxiliary checks. The analytic and dynamical arguments rely on written proofs.

Prepared with OpenAI Codex. The results, inputs and priority need independent review.
