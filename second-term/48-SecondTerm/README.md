# 48 · The second term in the Hausdorff gauge for rational avoidance

[Manuscript](Second-Term.pdf) · [LaTeX](Second-Term.tex)

The proposed correction contains a logarithmic term and an arithmetic constant involving the logarithmic derivative of the zeta function at two. Both can matter for the measure at equality. The draft assumes the finite-history result in [draft 47](https://github.com/Kohze/approximation-and-transport-2026-12-29/releases/tag/v1.25.0) and the marked-vector disintegration in [draft 46](https://github.com/Kohze/approximation-and-transport-2026-12-29/releases/tag/v1.24.0).

## Review priorities

1. Check the uniform freezing argument over the last squared-logarithmic number of blocks and the replacement by Haar probability.
2. Check both signs of the determinant, the lower endpoint in the integral and the averaging of the log of the marked height. The separate half from taking a logarithm affects the constant.
3. In Lemma 2, verify why two companion vectors cannot give the same reduced centre modulo one in the shear parameter. The triple bound is used only in the error term.

Run `python secondterm.py` with assertions enabled to reproduce [secondterm.json](secondterm.json), up to floating-point rounding in the numerical checks. The shear multiplicities are checked with integers. [SecondTerm.lean](../checks/SecondTerm.lean) checks selected scalar implications.

Prepared with OpenAI Codex. The results, dependencies and priority need independent review.