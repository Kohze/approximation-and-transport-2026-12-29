# 65 · Analytic rigidity and exact cusps at large Lagrange values

Robin Gounder (Vaionex Corporation) and Samuel Schmidt (Vaionex Corporation and Cornell University)

Correspondence · robin@vaionex.com

[PDF](65-CuspLimits/Cusp-Limits.pdf) · [LaTeX](65-CuspLimits/Cusp-Limits.tex) · [Review notes and tests](65-CuspLimits/README.md)

This draft proposes a common normalized limit for the two increments at every sufficiently large threshold, positive exactly at integers. It gives a uniform power error at integers and characterizes analytic maps with overlap of positive critical measure. The proof uses estimates from [draft 64](https://github.com/Kohze/approximation-and-transport-2026-12-29/releases/tag/v1.43.0).

OpenAI Codex helped develop the proofs, write the draft and prepare the checks. The analytic proofs and novelty require independent review.

Build with pdfLaTeX and Python using `python build_papers.py`. Check with Poppler using `python check_outputs.py`. With Lean 4.34.1 and a built checkout of mathlib at d13f23b723b8a846827a245b89c10fc7d3f11612, use `python checks/check.py --fresh --mathlib /path/to/mathlib CuspAlgebra`. The replay transcript omits local path prefixes.
