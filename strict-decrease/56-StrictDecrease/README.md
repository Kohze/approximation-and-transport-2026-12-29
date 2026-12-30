# 56 · Strict decrease of badly approximable dimensions and a local power bound

[Manuscript](Strict-Decrease.pdf) · [LaTeX](Strict-Decrease.tex)

The draft proposes a lower power bound on the drop in dimension as an approximation threshold increases on a compact subinterval of the small-constant regime. It includes radial changes of a positive Lipschitz directional threshold. The scalar precedent for strict increase in the reciprocal convention is [Moreira and Silva Villamil](https://arxiv.org/abs/2309.14646).

## Review priorities

1. Check Lemma 2 in the full group coordinates, especially the mesh in the block lower triangular component, the balance estimate for a changed witness and uniformity in the lower cutoff.
2. Check that the time indices in the forward and backward runs agree with the cuts of Lemma 3 and that the number of lengths pays for both connections.
3. Check that the marker is detected at just one integer time, and that perturbations from successors preserve data separation. Compare the compact construction in [draft 52](https://github.com/Kohze/approximation-and-transport-2026-12-29/releases/tag/v1.30.0) and the isolated-vector proposition in [draft 54](https://github.com/Kohze/approximation-and-transport-2026-12-29/releases/tag/v1.32.0).
4. The dimension interpretation uses [draft 53](https://github.com/Kohze/approximation-and-transport-2026-12-29/releases/tag/v1.31.0) and [draft 55](https://github.com/Kohze/approximation-and-transport-2026-12-29/releases/tag/v1.33.0).

Run `python markers.py` with assertions enabled to reproduce [markers.json](markers.json). [Markers.lean](../checks/Markers.lean) checks selected scalar implications.

Prepared with OpenAI Codex. The results, inputs and priority need independent review.