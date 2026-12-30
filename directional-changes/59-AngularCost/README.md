# 59 · Dimension loss under directional changes of an approximation threshold

[Manuscript](Directional-Changes.pdf) · [LaTeX](Directional-Changes.tex)

The comparison concerns ordered positive Lipschitz shapes, with a fixed positive lower bound and a common Lipschitz bound. The allowed upper scale depends on the exponents. The paper includes an example of adding a second norm condition near one direction, with integrated change asymptotic to a constant times the three-halves power of the threshold change.

## Review priorities

1. Check the use of [draft 58](https://github.com/Kohze/approximation-and-transport-2026-12-29/releases/tag/v1.36.0) on segments where the shape used for the test differs from the original one. Balance must be attained inside the segment for the estimate on endpoint failures.
2. Check the charging of the free time before each encounter and the Siegel volume estimate involving both directions.
3. Check how repeating the conditional cover forces the summed volume lower bound in Section 4.
4. Check the two independent plaque choices in the proof of the marker volume estimate, the block diagonal submersion and the separate argument with translated rational exclusions in dimension two. Track the order of the compactness choices.
5. Check the stability of separation for all later continuations, including different data lengths in Section 6.

Run `python angular.py` with assertions enabled to reproduce [angular.json](angular.json). [AngularCost.lean](../checks/AngularCost.lean) checks selected scalar implications. These checks cover parts of the proof only.

Prepared with OpenAI Codex. The results, inputs and priority need independent review.
