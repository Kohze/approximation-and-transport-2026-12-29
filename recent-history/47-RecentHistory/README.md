# 47 · A local test at the critical Hausdorff gauge for systems of linear forms

[Manuscript](Recent-History.pdf) · [LaTeX](Recent-History.tex)

In every matrix size, the proposed gauge for eventual avoidance uses ordinary finite volumes on the matrix torus. Each conditional probability looks back only the square of the logarithm of the block index, rounded up. The relevant regularity and decay assumptions are in Section 1. For powers above 1/2 the total correction to integrated volume is bounded. At smaller powers the finite-volume test still applies, but the draft does not assert a bounded correction or a fast computation.

## Review priorities

1. Compare [Simmons, Theorem 1.4](https://arxiv.org/abs/1509.03885) and [draft 46](https://github.com/Kohze/approximation-and-transport-2026-12-29/releases/tag/v1.24.0). The short-vector and boundary estimate in Lemma 2 uses an induction with larger smoothing parameters at earlier times. Check the order of choice of constants and the closure of the conditional survival bound.
2. In Section 4 check the alternating interval expansion and the separated hits forced by its remainder. The number of intervals can depend on the decay exponent. The main coefficients are independent of the starting block.
3. In Section 5 every iteration uses the same translated spatial mesh. In Section 6 the covering estimate needs relative boundary errors. The last part of the proof compares histories that differ only on a finite range and the short interval after it.

Run `python recent.py` with assertions enabled to reproduce [recent.json](recent.json). This checks finite identities and rational interval computations. The displayed probabilities illustrate dependence on the cut, without testing the asymptotic error at large time. [RecentHistory.lean](../checks/RecentHistory.lean) checks selected scalar implications.

Prepared with OpenAI Codex. The results, inputs and priority need independent review.