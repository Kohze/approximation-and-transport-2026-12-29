# 30 · Cusp occupation and rigidity for weighted matrix trajectories

[Manuscript](Occupation-and-Rigidity.pdf) · [LaTeX](Occupation-and-Rigidity.tex)

This draft prescribes distributions of escape depths, including arbitrary time dependence and compact connected families of limits. The dimension formulas use the expansion metric for all weights and the Euclidean metric when either list is constant. A separate argument gives a strict loss below the escape bound for a fixed non-Haar distribution on the finite part.

## Review priorities

1. The proof uses the slab calculation in [draft 28](https://github.com/Kohze/approximation-and-transport-2026-12-29/releases/tag/v1.6.0), the vector and middle-rank estimates in [draft 29](https://github.com/Kohze/approximation-and-transport-2026-12-29/releases/tag/v1.7.0) and double equidistribution of Kleinbock, Shi and Weiss.
2. Check the prescribed averages for both depths, especially at powers zero and one. The moving threshold statement is a separate variant.
3. For the strict dimension loss check the two block lengths with common height, the offset selection and the conditioning on whole witness tiles. The gap may depend on the target measure. The result concerns the finite part at a fixed escaped mass less than one.
4. The last section prescribes a compact connected family of limits through chains of small successive steps.

Run `python occupation.py` with assertions enabled in this directory to reproduce [occupation.json](occupation.json). These are finite scheduling tests with numerical rounding checks. [Occupation.lean](../checks/Occupation.lean) checks selected scalar inequalities.

Prepared with OpenAI Codex. The full proofs, applications of prior results and priority require independent review.
