# Draft 63 supplement · A disjoint-arc approximation for positive dimension increments

[Note](Disjoint-Arcs.pdf) · [LaTeX](Disjoint-Arcs.tex)

Supplement to [draft 63](https://github.com/Kohze/approximation-and-transport-2026-12-29/releases/tag/v1.41.0) with a quantitative approximation for the positive increment law and a finite computation through denominator 16,777,216. The parent release remains unchanged.

The argument uses Sections 4 and 6 of the parent manuscript. Review the contribution of the overlapping higher denominators after deleting the rare large weights and the bound on the region where the two positive parts can differ. The result gives an asymptotic error in integrated absolute value. A sharp amplitude threshold needs separate estimates.

Run with Python and NumPy 1.26.4, with assertions enabled and about 2 GB of available memory.

```
python sweep.py
python large_arc.py
```

The first script and sweep.json are copied from draft 63 for comparison. The second script recomputes large-arc.json with an independent sum over exact denominators. An initial local test with a 32-bit accumulator overflowed in the negative fraction statistic. The released computation uses 64-bit counts, compares against Python integer sums, and checks four cases against the event sweep. The large-threshold share is still about 0.527 at the largest size, compared with about 0.428 from the two-term expression and an asymptotic limit of 0.25. These are finite calculations on a series approximation. The code does not sample the dimension directly.

Prepared with OpenAI Codex. The note and its dependencies require independent mathematical and priority review.
