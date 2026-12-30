# 33 · The Hausdorff and packing dimensions of weighted singular matrices

[Manuscript](All-Weights.pdf) · [LaTeX](All-Weights.tex)

For arbitrary positive weights and every nontrivial matrix size, the proposed dimension loss is the fractional number of largest expansion speeds needed to reach total one. The manuscript includes the upper estimate and a construction with a bounded history of approximation equations. It covers both ordinary dimensions, arbitrary initial lattices, divergence on average and arbitrarily slow divergence.

## Review priorities

1. The paper includes the height proof of [draft 29](https://github.com/Kohze/approximation-and-transport-2026-12-29/releases/tag/v1.7.0) in its appendix. Check the treatment of vectors entering the cutoff, the rank at the block boundary and the conditioning argument. The paper uses quantitative nondivergence of Kleinbock and Margulis.
2. In Sections 2–4 the two orders of filling speeds serve different purposes. Check determinants at ties, the strict stopping index when the precision is a partial sum, and the final control of all earlier errors by younger errors.
3. In Section 5 check the matching argument for all ranks. One zero-gain basis wedge can occur. The proof uses two possible directions and a second compactness test to exclude simultaneous failure.
4. In Section 6 check the transfer of short vectors to common coordinates and the enlargement by free directions. Coordinates already controlled by the ordinary ball must keep the precision of that ball. Steps near the finitely many thresholds are estimated separately.

Run `python allweights.py --height 6 --histories 600` with assertions enabled to reproduce [allweights.json](allweights.json). The exact finite tests use positive integer weights before normalization and rational arithmetic for the retained equations. At the end of the finite histories the still pending equations are solved. The raw last center can fail the required precision.

[AllWeights.lean](../checks/AllWeights.lean) checks selected scalar steps only. Prepared with OpenAI Codex. The full proofs and the status of these claims relative to prior research need independent review.
