# 46 · Critical Hausdorff gauges for avoidance in systems of linear forms

[Manuscript](Matrix-Gauge.pdf) · [LaTeX](Matrix-Gauge.tex)

The proposed test covers a class of rates with volume per unit logarithmic time bounded by a constant times t to the power −p, with p > 2/3 and the regularity in Section 1. It applies to the logarithmic family in [Simmons, Example 1.6](https://arxiv.org/abs/1509.03885) at every positive parameter for the supremum norms. The claim does not cover the full range of that paper’s Theorem 1.4. Compare [draft 45](https://github.com/Kohze/approximation-and-transport-2026-12-29/releases/tag/v1.23.0) for irregular radii.

## Review priorities

1. Check the primitive pair estimate on Haar lattices, including the separate two-dimensional calculation.
2. Check the mask estimate in Section 3, especially the dependence on derivatives in [Kleinbock and Margulis, Theorem 2.3 and proof](https://arxiv.org/abs/math/0702433). The argument uses a longer delay before estimating pairs.
3. Check that the normalizing factors in Lemma 4 stay comparable across the longer delay. Section 5 sums errors over disjoint cells at varying scales. Section 6 transfers finite survival estimates to additional hits under a limiting measure.

Run `python matrixgauge.py` with assertions enabled to reproduce [matrixgauge.json](matrixgauge.json). This checks finite delayed comparisons and the determinant estimate with integers, plus numerical volume integrals. [MatrixGauge.lean](../checks/MatrixGauge.lean) checks selected scalar implications.

Prepared with OpenAI Codex. The results, inputs and priority need independent review.