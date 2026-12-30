# 53 · Continuity of badly approximable dimensions at small positive constants

[Manuscript](Continuity.pdf) · [LaTeX](Continuity.tex)

The draft gives a proposed proof of continuity in an interval of sufficiently small positive thresholds in all matrix sizes, for fixed arbitrary norms. The question is discussed after [Theorem 1.3 of Simmons](https://arxiv.org/abs/1509.03885). No effective endpoint, strict monotonicity or result on the whole parameter range is asserted.

## Review priorities

1. Read with [draft 52](https://github.com/Kohze/approximation-and-transport-2026-12-29/releases/tag/v1.30.0). The argument needs Theorem 1 there, including a compact region and common time bound for the connections that are uniform in the requested central accuracy.
2. Check the use of the entropy formula for leafwise measures and the comparison between compact survivors and local dimension in Lemmas 2 and 3.
3. Check the uniform thin-layer covering estimate on plaques, the passage from typical leaf dimension to subexponential clearance, and the loss of entropy from many endpoint obstructions in Lemmas 4 through 6.
4. In Sections 4 and 5, verify the order of the choices of the compact sets, plaque radius and shortest-length threshold, and the separation of the infinite concatenations away from their endpoints.

Run `python continuity.py` with assertions enabled to reproduce [continuity.json](continuity.json). Tests cover interval selection, the combinatorial covering count, clearance bounds and sums of pulled-back translations. [ContinuityWindow.lean](../checks/ContinuityWindow.lean) checks selected scalar inequalities.

Prepared with OpenAI Codex. The results, inputs and priority need independent review.