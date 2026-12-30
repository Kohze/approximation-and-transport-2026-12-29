# 27 · Slow divergence in the standard metric on expanding horospherical groups

[Manuscript](Slow-Divergence.pdf) · [LaTeX](Slow-Divergence.tex)

This draft concerns the full expanding subgroup for a diagonal flow with at least three distinct weights. It proposes two lower bounds for the ordinary Hausdorff dimension of the divergent set, even under an arbitrarily slow envelope on all logarithmic minima. If all positive weights coincide or all negative weights coincide, one of these bounds meets the comparison upper bound. The examples include diagonal flows with neutral directions. The paper does not deduce the dimension inside an arbitrary smaller subgroup.

## Review priorities

1. The expansion dimension and the upper comparison use [Solan’s general-flow theorem](https://arxiv.org/abs/2106.01707v2). Section 11.3 of that work is also a precursor for the reset construction. Check the transition through the rank-two interval and the initial extreme slope in this variant.
2. At the start of an excursion the initial slope must make a minimum-weight component large enough. This is the coefficient that turns the last-time inequalities into independent width restrictions.
3. Check the ordinary-ball intersection with the expansion boxes, including the matrix multiplication cross term, the orientation of the relative chart and the different starting thresholds for different rows.
4. The proof transfers ordinary covers to expansion covers on sets with uniform errors before using countable stability. It leaves a gap for some weights having several distinct values of each sign.

Run `python escape.py --max-d 11 --height 8 --trials 8700` with assertions enabled in this directory. The script tests reset and score formulas and the width computations on rational examples. It includes a test of the multiplication exponents and the telescoping count with all thresholds inserted as partition nodes. [ExpansionBoxes.lean](../checks/ExpansionBoxes.lean) checks selected scalar steps.

Prepared with OpenAI Codex. The full proof, external inputs and priority need independent review.
