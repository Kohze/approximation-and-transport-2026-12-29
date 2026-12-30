# 52 · Compact connections for diagonal flows on the space of lattices

[Manuscript](Compact-Connections.pdf) · [LaTeX](Compact-Connections.tex)

The draft studies connections between expanding and contracting plaques for two-block diagonal flows on unimodular lattices. It proposes a logarithmic time cost in the required precision of the central coordinate, with the whole trajectory inside a fixed compact set. The compact set depends on the initial compact region and the fixed plaque radii. Theorem 7 counts separated connections at every sufficiently large real time.

## Review priorities

1. Check the derivative rank in the iterated adjoint operator and the sublevel estimate on the full product of parameter spaces. The input need have no regularity in the matrix parameter.
2. In Proposition 2, check the use of smoothed marginals and the frequency summation with arbitrary attached factors. The two draws must be independent.
3. In Theorem 1, check the order of choices for the density ball and the last coarse return. The separators are fixed before the pairs are drawn.
4. In Theorem 7, check the dependence of constants on the permitted entropy loss and the recovery of the individual returns from the lifts at junctions.

Run `python connections.py` with assertions enabled and SymPy installed (tested with 1.14.0) to reproduce [connections.json](connections.json). The script checks exact identities, spanning ranks and finite concatenation equations with formal right factors. It does not construct lattice returns. [Steering.lean](../checks/Steering.lean) checks block identities for rectangular matrices assuming a two-sided inverse.

Prepared with OpenAI Codex. The results, inputs and priority need independent review.