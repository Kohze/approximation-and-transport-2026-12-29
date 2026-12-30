# 66 · Joint Lagrange ratios and approximation in congruence classes

Robin Gounder (Vaionex Corporation) and Samuel Schmidt (Vaionex Corporation and Cornell University)

Correspondence · robin@vaionex.com

[PDF](66-JointRatios/Joint-Ratios.pdf) · [LaTeX](66-JointRatios/Joint-Ratios.tex) · [Review notes and tests](66-JointRatios/README.md)

The manuscript proposes a criterion for simultaneous Lagrange ratios, a prescription theorem on the inverse limit of projective residue classes and a uniform two-term asymptotic for the dimension deficit. It includes a direct proof of the dimension statements.

OpenAI Codex helped develop the proofs, write the draft and prepare the checks. The analytic proofs and novelty require independent review.

Build with pdfLaTeX and Python using `python build_papers.py`. Check with Poppler using `python check_outputs.py`. With Lean 4.34.1 and a built checkout of mathlib at d13f23b723b8a846827a245b89c10fc7d3f11612, use `python checks/check.py --fresh --mathlib /path/to/mathlib RatioCriterion`. The replay transcript omits local path prefixes.
