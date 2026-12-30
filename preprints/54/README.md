# Exact levels and directions in matrix Lagrange spectra

Robin Gounder and Samuel Schmidt · 30 December 2026

[PDF](Exact-Levels.pdf) · [LaTeX](Exact-Levels.tex) · [Initial archive](https://github.com/Kohze/approximation-and-transport-2026-12-29/tree/v1.52.0/preprints/54) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

Compile the source with XeLaTeX three times using Times New Roman and newtxmath. See the [collection](../README.md) for publication and licensing details.

## Verification

[Earlier computational checks](https://github.com/Kohze/approximation-and-transport-2026-12-29/tree/v1.52.0/exact-levels/54-ExactRay) · [Lean setup and scope](../lean/README.md)

The following modules check selected steps. The full mathematical arguments remain subject to independent review.

[CutInterval](../lean/CutInterval.lean) · [ExactRay](../lean/ExactRay.lean) · [SignCut](../lean/SignCut.lean) · [TranslateHeight](../lean/TranslateHeight.lean)

### Additional numerical checks

Use a working copy of the [checks directory](checks/) with Python 3.11 or later and assertions enabled. These commands create or replace JSON outputs in the working directory. Install NumPy and SciPy. See the [interval bounds and memory requirements](checks/scalar-certificate.md).

~~~text
python verify_scalar.py 6 4
python verify_scalar.py 7 4
python verify_scalar.py 8 3
python verify_pair.py 2
python class_heights.py
~~~
