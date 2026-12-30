# 43 · Selective rational approximation and the sharp cost of exclusion

[Manuscript](Selective-Approximation.pdf) · [LaTeX](Selective-Approximation.tex)

The requests can involve different denominator sets, different error windows and nonmonotone radius functions. Theorem 1 imposes a separate divergent Jordan totient series for each request and a weighted convergence test for each exclusion. Theorem 2 gives the lower obstruction to reducing the exclusion weight. Corollary 4 treats prescribed ordinary order with countably many restricted denominator sets, including the endpoint 1+1/n. See also [draft 42](https://github.com/Kohze/approximation-and-transport-2026-12-29/releases/tag/v1.20.0).

## Review priorities

1. Check the separation between different groups of radii, including groups truncated by Jordan totient mass. The other case uses one denominator per step.
2. Check the order of choices in Section 4. The conditional estimate is summed on tails fixed before choosing the finite groups for that step.
3. For sharpness the one-dimensional obstruction is a primitive fraction forced by modular inversion. The higher-dimensional obstruction uses the finite ordinary order bound after reduction. The theorem concerns universal sufficient weights. It gives no necessity for a particular exclusion system.

Run `python selective.py` with assertions enabled to reproduce [selective.json](selective.json). The script checks forced neighbors at seven primorials, determinant counts and the truncation bound. [Selective.lean](../checks/Selective.lean) checks a few scalar steps.

Prepared with OpenAI Codex. The results and their priority need independent review.