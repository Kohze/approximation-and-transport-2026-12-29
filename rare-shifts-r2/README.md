# Draft 8 · Revision 2 · Rare perturbations of quadratic transport recover the law of a summand

Robin Gounder (Vaionex Corporation) and Samuel Schmidt (Vaionex Corporation and Cornell University)

Correspondence · robin@vaionex.com

[PDF](08-Rare-R2/Rare-Shifts.pdf) · [LaTeX](08-Rare-R2/Rare-Shifts.tex) · [Review notes and tests](08-Rare-R2/README.md)

Revision 2 of draft 8 gives a test for a prescribed polynomial and logarithmic tail bound using two rare shifts per sign. Changing the sample size recovers normalized excess moments below the tail exponent. A second probability cancels the leading logarithmic bias. The application to cancellation across Wasserstein orders uses the earlier transport expansion.

OpenAI Codex helped develop the proofs, write the draft and prepare the checks. The written proofs and novelty require independent review.

Build with pdfLaTeX and Python using `python build_papers.py`. Check with Poppler using `python check_outputs.py`. With Lean 4.34.1 and a built checkout of mathlib at d13f23b723b8a846827a245b89c10fc7d3f11612, use `python checks/check.py --fresh --mathlib /path/to/mathlib RareTail`. The replay transcript omits local path prefixes.
