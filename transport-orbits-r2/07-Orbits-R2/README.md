# 7 · Recovering lattice orbits from two transport costs in the central limit theorem

**Revision 2** · 30 December 2026

**Robin Gounder** (Vaionex Corporation) and **Samuel Schmidt** (Vaionex Corporation and Cornell University)

Correspondence · robin@vaionex.com

[Manuscript](Transport-Orbits.pdf) · [LaTeX](Transport-Orbits.tex) · [Earlier manuscript and review notes](https://github.com/Kohze/approximation-and-transport-2026-12-29/tree/v1.42.0/07-Orbits)

## New results and review priorities

- **Sections 6 and 7.** Arbitrarily accurate uniform returns at unbounded shifts characterize a real multiple of a degree-d number field. Check the uniform choice of the integer label near a compact set of regular lattices and the dependence on the lower bound for bad approximation. The test takes a limit in sample size separately at each fixed shift. It gives no stopping rule from a finite data set.
- **Theorems 17 and 19.** The small-return exponent is the dimension after dividing by translation symmetries. The Fourier mass above angular frequency R has leading term A/(13π R¹³), where A measures the squared jumps per unit time. Check the order of the derivative, the negative mass from divisibility by two and the normalization of the real Fourier transform. The frequency group may be dense.
- **Section 8.** The limiting quadratic energy on a compact invariant family has a smooth extension by a dyadic Poisson argument. The finite observations also control the character norms at other finite orders. Their interpretation as unperturbed subsequential costs uses [Almost periodic transport costs and number fields](https://github.com/Kohze/mathematics-manuscripts-2026-12-20/releases/tag/transport-periods-2026-12-21), equation (10), under its hypotheses on the smooth term. Check the scaling of the first coordinate by the inverse covolume and the factor of two in time.
- **Section 9.** There are two different estimates of order δ log(1/δ). Theorem 21 allows all shifts above a positive threshold on a uniformly badly approximable family. Theorem 22 allows all directions for shifts in a compact subinterval of positive times. Its argument clips the signal only after excluding long intervals with small discrepancy far from the periodic lattices. Review the cost of the bad integers and the order in which the geometric and signal tolerances are chosen. The lower bound is for a particular planar law and a fixed multiple of the golden period. Sparse defects give nonquadratic examples of zero mean discrepancy.
- **Earlier sections.** The finite lattice law and the two amplitudes are part of the test. The uniform relative approximation through excursions and short-interval inverse in Sections 1–4 remain central to this revision. Matching higher moments is unnecessary for the two-amplitude difference. The two individual scaled costs may diverge.

## Reproduction and limits

Run from this directory with Python 3.11 and assertions enabled. The numerical checks use NumPy 1.26, SciPy 1.11 and mpmath 1.3.

```
python field_returns.py --power 15 --out replay.json
python check_orbits.py
python check_geometry.py
python check_tetralattice.py
```

[Fourier and digit tests](field_returns.py) · [Results](field_returns.json)

The arithmetic of the spectrum is compared with a direct transform of the undifferentiated lattice sum, computed at 32,768 time samples and 52 decimal digits of working precision. The jumps are summed separately. The sparse test uses a two at every square, pads the future digits and uses twelve quadrature nodes per continued fraction cell. It compares logarithmic lattice signals at the golden shift. Truncation, aliasing and roundoff errors are not certified.

[Cost quadrature](check_orbits.py) · [Log](check_orbits.log) · [Local conditioning](check_geometry.py) · [Log](check_geometry.log) · [Integer example](check_tetralattice.py) · [Log](check_tetralattice.log)

The original three computations were rerun. Quadrature of the costs can lose precision from subtracting the individual terms. The geometry test chooses different observation times at different lattices. The integer calculation checks a four-dimensional example and its positive control.

[Lean source](../checks/FieldReturn.lean) · [Fresh replay](../checks/FieldReturn.log)

The scalar proof checks that a uniformly bounded expanding multiple vanishes, a determinant identity and the final digit obstruction from two integer determinant conditions. Neither the passage to the determinant conditions nor the analytic, geometric, entropy or probabilistic arguments are formalized.

## AI disclosure

OpenAI Codex helped compare the manuscripts, develop and revise the arguments, write and run the computations and formalize the selected steps. Independent mathematical and bibliographic review is pending.
