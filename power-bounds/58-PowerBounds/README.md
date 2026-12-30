# 58 · Power bounds for badly approximable dimensions from compact connections

[Manuscript](Power-Bounds.pdf) · [LaTeX](Power-Bounds.tex)

The draft proposes a power upper modulus for the dimension function at small positive thresholds. For each upper exponent strictly below one the permitted range may depend on the exponent. The lower power bound is from [draft 56](https://github.com/Kohze/approximation-and-transport-2026-12-29/releases/tag/v1.34.0). The paper makes no Lipschitz or differentiability claim.

## Review priorities

1. Check Lemma 3 against the abundance estimate in [draft 52, Theorem 7](https://github.com/Kohze/approximation-and-transport-2026-12-29/releases/tag/v1.30.0). The cancellation relies on the central volume factor with the correct exponent and on uniform separation.
2. Check the smoothing of a target that is thick only in the nonexpanding coordinates in Lemma 4. In particular the derivative estimate must be proportional to target volume.
3. Check how the projected parameter balls in Section 4 are counted after a free time interval, the two unusable endpoint runs, and the independence of the exponential coefficients from the compact lower cutoff.
4. Compare the recording of a single index per selected interval to [draft 57](https://github.com/Kohze/approximation-and-transport-2026-12-29/releases/tag/v1.35.0). The same cover needs to give the estimate for typical orbits.

Run `python volume.py` with assertions enabled to reproduce [volume.json](volume.json). [WindowVolume.lean](../checks/WindowVolume.lean) checks selected scalar implications.

Prepared with OpenAI Codex. The results, inputs and priority need independent review.