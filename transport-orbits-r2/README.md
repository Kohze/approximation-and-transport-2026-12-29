# Draft 7 · Revision 2 · Recovering lattice orbits from two transport costs in the central limit theorem

Robin Gounder (Vaionex Corporation) and Samuel Schmidt (Vaionex Corporation and Cornell University)

Correspondence · robin@vaionex.com

[PDF](07-Orbits-R2/Transport-Orbits.pdf) · [LaTeX](07-Orbits-R2/Transport-Orbits.tex) · [Review notes and tests](07-Orbits-R2/README.md)

Revision 2 of draft 7 characterizes number fields by approximate returns of two perturbed quadratic costs. It gives a sharp Fourier tail, recovers limiting transport profiles and bounds the packing dimension of directions returning in mean. Sparse changes of continued fraction digits preserve the distribution of all bounded observation windows while destroying the field condition.

OpenAI Codex helped develop the proofs, write the draft and prepare the checks. The written proofs and novelty require independent review.

Build with pdfLaTeX and Python using `python build_papers.py`. Check with Poppler using `python check_outputs.py`. With Lean 4.34.1 and a built checkout of mathlib at d13f23b723b8a846827a245b89c10fc7d3f11612, use `python checks/check.py --fresh --mathlib /path/to/mathlib FieldReturn`. The replay transcript omits local path prefixes.
