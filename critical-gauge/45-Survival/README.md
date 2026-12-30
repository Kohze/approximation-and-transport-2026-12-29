# 45 · The critical gauge for rational avoidance and exact approximation

[Manuscript](Survival.pdf) · [LaTeX](Survival.tex)

Under the slow divergence assumption (1), the proposed measure test for eventual avoidance uses the multiplicative size of the gauge at the critical exponent. Exact approximation has a different answer there. The paper also treats prescribed compact sets of normalized errors. Section 5 gives two gauges at equality in [Simmons, Theorem 1.4](https://arxiv.org/abs/1509.03885) with different answers for avoidance. The unrestricted equality problem remains outside this result.

## Review priorities

1. The proof uses [draft 44, Lemma 3](https://github.com/Kohze/approximation-and-transport-2026-12-29/releases/tag/v1.22.0) with a varying exponent from [Koukoulopoulos, Maynard and Yang, Proposition 7.2](https://arxiv.org/abs/2404.14628). Check the summability in Lemma 3 here and the omission of the previous block in the discrepancy estimate.
2. Lemma 4 converts total errors on each partition into a density bound. Check the use of disjoint cells at different levels. Proposition 5 uses the result with a uniform constant as the starting denominator goes to infinity.
3. For the lower bound in Theorem 2, the allowed regions shrink slowly enough to retain infinite extra volume in every basis box meeting the target compact set.

Run `python survival.py` with assertions enabled to reproduce [survival.json](survival.json). It tests the finite recurrence, disjoint cells and volume identities. [Survival.lean](../checks/Survival.lean) checks selected scalar implications.

Prepared with OpenAI Codex. The results, dependencies and priority need independent review.