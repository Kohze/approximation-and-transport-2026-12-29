# Formal evidence

Each Lean file checks a specified auxiliary result under the hypotheses in its source. None verifies an entire research draft. The corresponding log gives the source digest, pinned mathlib revision, Lean version, compilation and fresh kernel replay status. Absolute working paths have been shortened.

| Manuscript | Files |
|---|---|
| 17 | Level |
| 18 | WindowCost, WindowGap |
| 19 | Envelope |
| 20 | Obstacles |
| 21 | Variation |
| 22 | Tracking |
| 23 | ClippedRow, UniformExcess |

With a built checkout of mathlib at `d13f23b723b8a846827a245b89c10fc7d3f11612`, Lean 4.34.1 and Python with assertions enabled, run from this directory:

```
python check.py --mathlib /path/to/mathlib --fresh
```

Append module names without the file extension to select only those checks. The output directory is local to this folder.
