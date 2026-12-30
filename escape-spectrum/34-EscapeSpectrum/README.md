# 34 · Escape spectra of weighted matrices and the distribution of depth

[Manuscript](Escape-Spectrum.pdf) · [LaTeX](Escape-Spectrum.tex)

This draft proposes a piecewise linear joint spectrum for all positive weights. It also treats simultaneous fixed and moving thresholds, distributions of escape depths with slowly varying mean mass and compact connected families of limits.

## Review priorities

1. Check the finite-time upper estimates from [draft 29](https://github.com/Kohze/approximation-and-transport-2026-12-29/releases/tag/v1.7.0) and the strict gap for a fixed empirical measure from [draft 30](https://github.com/Kohze/approximation-and-transport-2026-12-29/releases/tag/v1.8.0).
2. The main construction uses [draft 33](https://github.com/Kohze/approximation-and-transport-2026-12-29/releases/tag/v1.11.0) with a different diagonal rescaling. Check the gain at fractional precision and the truncation before the end of each group. At a regime change the uncompleted equations are deliberately omitted from the estimates.
3. Check the accumulated time changes, the normalization for boxes and the approximation of the running mean. The depth distribution theorem assumes slowly varying mean mass. The fixed and moving pairs are realized on a common set for a prescribed threshold function.
4. The packing and Hausdorff dimensions concern ordinary Euclidean balls. The count used to eliminate unintended empirical measures is for rectangles.

Run `python spectrum.py` with assertions enabled to reproduce [spectrum.json](spectrum.json). [EscapeSpectrum.lean](../checks/EscapeSpectrum.lean) checks selected scalar steps.

Prepared with OpenAI Codex. The full proofs, previous manuscripts and priority need independent review.
