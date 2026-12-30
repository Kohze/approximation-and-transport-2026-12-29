# Escape spectra of weighted matrices and the distribution of depth

Robin Gounder and Samuel Schmidt · 30 December 2026

[PDF](Escape-Spectrum.pdf) · [LaTeX](Escape-Spectrum.tex) · [Initial archive](https://github.com/Kohze/approximation-and-transport-2026-12-29/tree/v1.52.0/preprints/34) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

Compile the source with XeLaTeX three times using Times New Roman and newtxmath. See the [collection](../README.md) for publication and licensing details.

## Verification

[Earlier computational checks](https://github.com/Kohze/approximation-and-transport-2026-12-29/tree/v1.52.0/escape-spectrum/34-EscapeSpectrum) · [Lean setup and scope](../lean/README.md)

The following modules check selected steps. The full mathematical arguments remain subject to independent review.

[EscapeSpectrum](../lean/EscapeSpectrum.lean) · [FirstDeficit](../lean/FirstDeficit.lean) · [SpeedBand](../lean/SpeedBand.lean)

### Additional numerical checks

Use a working copy of the [checks directory](checks/) with Python 3.11 or later and assertions enabled. These commands create or replace JSON outputs in the working directory.

~~~text
python profile_cost.py --full
~~~
