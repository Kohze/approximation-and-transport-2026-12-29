# 37 · Failure of primitive counts without empty subsequences

[Manuscript](Contact-Sets.pdf) · [LaTeX](Contact-Sets.tex)

A proposed geometric dimension formula distinguishing pointwise and uniform exclusion of empty subsequences. Smooth hypersurfaces satisfy a rigidity condition on their normals. On one prime interval a single covering step can serve two ends of a gap, with every effective base between a and a squared possible. The exact dimension formula assumes a base above 16. In the example at the end of Section 6, the two dimensions are 15/31 and 511/1023 for the same prescribed compact set.

## Review priorities

1. The uniform covering rule uses distance to the whole peak set. For boxes it reduces to ordinary exponential covers. Pointwise exclusion uses distance to each set in a compact exhaustion.
2. Check the denominator extraction and the simultaneous control off the peak set in the box case. The score identities are from [draft 15](https://github.com/Kohze/approximation-and-transport-2026-12-29/releases/tag/v1.1.0), the history count from [draft 35](https://github.com/Kohze/approximation-and-transport-2026-12-29/releases/tag/v1.13.0) and the direct construction from [draft 36](https://github.com/Kohze/approximation-and-transport-2026-12-29/releases/tag/v1.14.0).
3. In Section 6 check separation of the protected children and the Baire step involving an arbitrary compact exhaustion. The example uses a different ordering of the same lengths to change the pointwise dimension.

Run `python contact.py` with assertions enabled to reproduce [contact.json](contact.json). [Shells.lean](../checks/Shells.lean) checks selected contact and endpoint formulas and scalar bounds.

Prepared with OpenAI Codex. The results, dependencies and novelty need independent review.
