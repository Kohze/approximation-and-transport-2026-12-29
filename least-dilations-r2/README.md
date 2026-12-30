# Draft 5 · Revision 2 · Least dilations on the Dirichlet fibre of the intermediate spectrum

Robin Gounder (Vaionex Corporation) and Samuel Schmidt (Vaionex Corporation and Cornell University)

Correspondence · robin@vaionex.com

[PDF](05-Dilations-R2/Open-Dilation.pdf) · [LaTeX](05-Dilations-R2/Open-Dilation.tex) · [Review notes and tests](05-Dilations-R2/README.md)

Revision 2 of draft 5 gives a rational nine-dimensional example in which the minimum number of pieces per period has reciprocal growth at an excluded least dilation. The proof gives the logarithmic second term as well. A second theorem estimates complexity uniformly through a closed endpoint, allowing the exponent data to vary.

OpenAI Codex helped develop the proofs, write the draft and prepare the checks. The written proofs and novelty require independent review.

Build with pdfLaTeX and Python using `python build_papers.py`. Check with Poppler using `python check_outputs.py`. With Lean 4.34.1 and a built checkout of mathlib at d13f23b723b8a846827a245b89c10fc7d3f11612, use `python checks/check.py --fresh --mathlib /path/to/mathlib Endpoint Deletion PowerEndpoint`. The replay transcript omits local path prefixes.
