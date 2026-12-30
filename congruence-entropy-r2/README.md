# Draft 67 · Revision 2 · An entropy formula for the dimension cost of congruence restrictions

Robin Gounder (Vaionex Corporation) and Samuel Schmidt (Vaionex Corporation and Cornell University)

Correspondence · robin@vaionex.com

[PDF](67-Entropy-R2/Entropy-and-Congruences.pdf) · [LaTeX](67-Entropy-R2/Entropy-and-Congruences.tex) · [Review notes and tests](67-Entropy-R2/README.md)

Revision 2 of draft 67 adds an overlap transition for the equality profiles of the congruence dimension formula. It also gives an explicit additive constant for the logarithms of two spectral extrema. The transition uses the weighted Gál preprint and the sharper comparison uses the weighted cube estimate in the Airy preprint.

OpenAI Codex helped develop the proofs, write the draft and prepare the checks. The written proofs and novelty require independent review.

Build with pdfLaTeX and Python using `python build_papers.py`. Check with Poppler using `python check_outputs.py`. With Lean 4.34.1 and a built checkout of mathlib at d13f23b723b8a846827a245b89c10fc7d3f11612, use `python checks/check.py --fresh --mathlib /path/to/mathlib PrimeEnergy CuspResponse`. The replay transcript omits local path prefixes.
