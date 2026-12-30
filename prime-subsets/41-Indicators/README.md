# 41 · How much do prime-subset tests determine? Sharp dimension bounds at every finite order

[Manuscript](Indicator-Rigidity.pdf) · [LaTeX](Indicator-Rigidity.tex)

The proposed maximum Hausdorff dimension for a single list of prime-subset orders is 1/(1+t) at every finite ordinary order t. This removes intermediate weights from the exact conclusion of draft 40. A sharp one-sided comparison with error δ covers t=1 and δ<t−1. At larger errors for t above one the diameter problem is left open here. The exact conclusion uses all infinite subsets as well as the finite ones.

## Review priorities

1. The proof uses a single reference sequence and a near-minimizer over assignments of logarithmic costs. Every later competitor gets its own test set. Check why the earlier counting estimate still uses a common assignment.
2. In Section 3, simultaneous updates for all sufficiently good denominators use summability over logarithmic scales. Check the thresholding step producing an indicator and the strict error condition. Section 4.1 handles the endpoint by a separate argument.
3. For sharpness the reference attains the largest tail profile. The comparison examples use [draft 40, Proposition 7](https://github.com/Kohze/approximation-and-transport-2026-12-29/releases/tag/v1.18.0). Compare [draft 38](https://github.com/Kohze/approximation-and-transport-2026-12-29/releases/tag/v1.16.0) for almost sure rigidity.

Run `python indicators.py` with assertions enabled to reproduce [indicators.json](indicators.json). The script includes finite arithmetic examples and floating-point cost checks. [Indicators.lean](../checks/Indicators.lean) checks selected threshold and comparison inequalities.

Prepared with OpenAI Codex. The results, dependencies and priority need independent review.
