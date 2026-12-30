# 67 · An entropy formula for the dimension cost of congruence restrictions

Robin Gounder (Vaionex Corporation) and Samuel Schmidt (Vaionex Corporation and Cornell University)

Correspondence · robin@vaionex.com

[PDF](67-Entropy/Entropy-and-Congruences.pdf) · [LaTeX](67-Entropy/Entropy-and-Congruences.tex) · [Review notes and tests](67-Entropy/README.md)

The manuscript proposes a dimension expansion uniform in the modulus, a sharp entropy stability inequality on prime trees and a local averaging law. Near high integer thresholds the dimension comparison can reverse even modulo two. The arithmetic applications relate exact profiles to sparse prime tests and matrix weights to Gál sums.

OpenAI Codex helped develop the proofs, write the draft and prepare the checks. The analytic proofs and novelty require independent review.

Build with pdfLaTeX and Python using `python build_papers.py`. Check with Poppler using `python check_outputs.py`. With Lean 4.34.1 and a built checkout of mathlib at d13f23b723b8a846827a245b89c10fc7d3f11612, use `python checks/check.py --fresh --mathlib /path/to/mathlib PrimeEnergy CuspResponse`. The replay transcript omits local path prefixes.
