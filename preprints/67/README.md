# An entropy formula for the dimension cost of congruence restrictions

Robin Gounder and Samuel Schmidt · 30 December 2026

[PDF](Entropy-and-Congruences.pdf) · [LaTeX](Entropy-and-Congruences.tex) · [Initial archive](https://github.com/Kohze/approximation-and-transport-2026-12-29/tree/v1.52.0/preprints/67) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

Compile the source with XeLaTeX three times using Times New Roman and newtxmath. See the [collection](../README.md) for publication and licensing details.

## Verification

[Earlier computational checks](https://github.com/Kohze/approximation-and-transport-2026-12-29/tree/v1.52.0/congruence-entropy-r2/67-Entropy-R2) · [Lean setup and scope](../lean/README.md)

The following modules check selected steps. The full mathematical arguments remain subject to independent review.

[CappedEntropy](../lean/CappedEntropy.lean) · [CubeTruncation](../lean/CubeTruncation.lean) · [CuspResponse](../lean/CuspResponse.lean) · [OffsetRange](../lean/OffsetRange.lean) · [PrimeEnergy](../lean/PrimeEnergy.lean)

### Additional numerical checks

Use a working copy of the [checks directory](checks/) with Python 3.11 or later and assertions enabled. These commands create or replace JSON outputs in the working directory. The spectral calculation requires NumPy.

~~~text
python entropy_check.py
python offset_check.py
python covariance.py
python spectral_probe.py
~~~
