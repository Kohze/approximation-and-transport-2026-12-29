# 44 · Exact rational approximation in the Duffin–Schaeffer convergence case

[Manuscript](Exact-Windows.pdf) · [LaTeX](Exact-Windows.tex)

A Jordan totient series tests Hausdorff measure for exact approximation. The standing volume convergence hypothesis is essential to the argument. There is no monotonicity assumption on the radii. Theorem 1 treats primitive pairs and prescribed normalized errors. For unrestricted pairs Corollary 2 takes the maximum radius over multiples and allows prescribed compact error sets on the unit sphere.

## Review priorities

1. Check the reduction to the exceptional one-dimensional tail after applying [draft 43, Corollary 3](https://github.com/Kohze/approximation-and-transport-2026-12-29/releases/tag/v1.21.0).
2. In Lemma 3 the overlap counts multiplicity even for the same denominator. Section 2 uses [Koukoulopoulos, Maynard and Yang, Proposition 7.2](https://arxiv.org/abs/2404.14628). Check the weights and parameters, especially for intervals larger than the grid spacing.
3. In Sections 3 and 4 check the choice of two tail cutoffs, the retained weight in a single group, and the transition from interval overlap length to conditional probability.

Run `python exactwindows.py` with assertions enabled to reproduce [exactwindows.json](exactwindows.json). The script checks determinant multiplicities, the quadratic form for the sieve and the intersection charge. [ExactWindows.lean](../checks/ExactWindows.lean) checks selected scalar implications.

Prepared with OpenAI Codex. The results, dependencies and priority need independent review.