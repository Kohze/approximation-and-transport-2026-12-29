# 40 · Sharp dimension bounds for fibres of mixed approximation profiles

[Manuscript](Mixed-Fibers.pdf) · [LaTeX](Mixed-Fibers.tex)

A proposed sharp bound for every finite ordinary order t. The largest Hausdorff dimension for a single bounded-weight profile is 1/(1+t). At order one, even the sparse indicator tests give a sharp stability law of (1+δ)/2 for diameter at most δ. The manuscript includes the lower constructions. Compare [draft 38](https://github.com/Kohze/approximation-and-transport-2026-12-29/releases/tag/v1.16.0) on typical rigidity and [draft 39](https://github.com/Kohze/approximation-and-transport-2026-12-29/releases/tag/v1.17.0) on exceptional level sets.

## Review priorities

1. The proof in Sections 2 and 3 chooses one cost assignment for the family. Its improvement can depend on the individual number. Only the original assignment enters the final cover. Check the Euler product and summability under simultaneous updates along a subsequence.
2. The sparse indicator tests in Section 4 allow all sets with convergent prime sums at every positive power. Check the averaging over adjacent continued-fraction denominators and the optimization across bins.
3. In Section 5 the forced prime changes with the scale. Check the uniform choice of the measure, the lower estimate on every weight and the countable reduction for nonselected denominators.

Run `python fibers.py` with assertions enabled to reproduce [fibers.json](fibers.json). These are finite floating-point checks. [Fibers.lean](../checks/Fibers.lean) checks selected cost, rounding and dimension inequalities.

Prepared with OpenAI Codex. The results and priority need independent review.
