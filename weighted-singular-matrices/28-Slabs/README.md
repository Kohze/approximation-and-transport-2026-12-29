# 28 · Slow divergence and thin slabs for weighted singular matrices

[Manuscript](Weighted-Singular-Matrices.pdf) · [LaTeX](Weighted-Singular-Matrices.tex)

The proposed lower bound for weighted singular matrices is preserved between two separated escape rates. It gives the full known dimension in the vector case. The general matrix upper bound remains open here.

**Citation correction for draft 27.** The background reference to arXiv:2410.09742 was withdrawn. Use [Yang and Zhu](https://arxiv.org/abs/2609.35009v1) and [Mirzadeh](https://arxiv.org/abs/2612.00721) for the weighted vector upper bound. Draft 27 uses Solan’s theorem for its own upper bound.

## Review priorities

1. Check the threshold schedule and the change from the infinite sum of increments to the finite center during an overlap. The contracting coordinates of the incoming vector need an exponentially small bound at the endpoint.
2. Check the polynomial minor test on the first slab, especially when the rank exceeds the positive dimension.
3. For one expanding coordinate check primitive lifts from a varying projected lattice, the rank-two exterior estimate when the ambient dimension is three, and the multiplicity bound. This is the essential extra argument in the vector result.
4. The proof uses quantitative nondivergence of Kleinbock and Margulis and adapts ideas from Mirzadeh. The vector dimension upper bounds are external.

Run `python slabs.py` in this directory with assertions enabled to reproduce [slabs.json](slabs.json). This enumerates polynomial terms and tests column substitution and primitive counts. [ThinSlabs.lean](../checks/ThinSlabs.lean) checks selected scalar steps.

Prepared with OpenAI Codex. The written proof, priority and the application of external inputs require independent review.
