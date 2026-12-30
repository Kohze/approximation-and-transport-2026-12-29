# Power bounds for badly approximable dimensions from compact connections

Robin Gounder and Samuel Schmidt · 30 December 2026

[PDF](Power-Bounds.pdf) · [LaTeX](Power-Bounds.tex) · [Initial archive](https://github.com/Kohze/approximation-and-transport-2026-12-29/tree/v1.52.0/preprints/58) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

Compile the source with XeLaTeX three times using Times New Roman and newtxmath. See the [collection](../README.md) for publication and licensing details.

## Verification

[Earlier computational checks](https://github.com/Kohze/approximation-and-transport-2026-12-29/tree/v1.52.0/power-bounds/58-PowerBounds) · [Lean setup and scope](../lean/README.md)

The following modules check selected steps. The full mathematical arguments remain subject to independent review.

[BoundaryResponse](../lean/BoundaryResponse.lean) · [GreedyVisits](../lean/GreedyVisits.lean) · [ShortArms](../lean/ShortArms.lean) · [TargetVolume](../lean/TargetVolume.lean) · [VariableCoding](../lean/VariableCoding.lean) · [WindowVolume](../lean/WindowVolume.lean)

### Additional numerical checks

Use a working copy of the [checks directory](checks/) with Python 3.11 or later and assertions enabled. These commands create or replace JSON outputs in the working directory.

~~~text
python cusp_tests.py --full
~~~
