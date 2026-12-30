# Analytic rigidity and exact cusps at large Lagrange values

Robin Gounder and Samuel Schmidt · 30 December 2026

[PDF](Cusp-Limits.pdf) · [LaTeX](Cusp-Limits.tex) · [Initial archive](https://github.com/Kohze/approximation-and-transport-2026-12-29/tree/v1.52.0/preprints/65) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

Compile the source with XeLaTeX three times using Times New Roman and newtxmath. See the [collection](../README.md) for publication and licensing details.

## Verification

[Earlier computational checks](https://github.com/Kohze/approximation-and-transport-2026-12-29/tree/v1.52.0/cusp-limits/65-CuspLimits) · [Lean setup and scope](../lean/README.md)

The following modules check selected steps. The full mathematical arguments remain subject to independent review.

[CuspAlgebra](../lean/CuspAlgebra.lean) · [RationalArms](../lean/RationalArms.lean) · [ShortArms](../lean/ShortArms.lean)

### Additional numerical checks

Use a working copy of the [checks directory](checks/) with Python 3.11 or later and assertions enabled. These commands create or replace JSON outputs in the working directory. The first two commands use the supplied cusp-vectors.json as input.

~~~text
python explicit_cusp.py
python independent_cusp.py
python robust_cases.py --full
~~~
