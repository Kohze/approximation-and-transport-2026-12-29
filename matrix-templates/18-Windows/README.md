# 18 · Joint frequencies of successive minima

Read Joint-Windows.pdf. The theorem reduces simultaneous two-sided frequency data to a finite family of linear programs. The calculation of the largest separation is a separate corollary.

## Reproduce the checks

Run in this directory with Python 3, using the standard library and assertions enabled. Keep potential.py alongside joint_cost.py.

```
python windows.py --examples --out examples.json
python check_windows.py --max-d 10 --trials 24
python joint_cost.py --max-d 72
python check_gap.py --max-d 640
python potential.py --max-d 84
```

The solver returns exact rational certificates. Its objective is the dimension deficit. See examples.json for inputs and outputs. The independent small checks compare lower-only cases with a graph computation and two-sided cases with rational bounds and certificates. The main large check uses dynamic programming over all ordered decorations and all admissible stationary splits. The maximum-gap check enumerates the splits directly. The last, optional, program tests a two-block version including the sign of a potential. Its sign test is not a hypothesis of the three-block argument.

The checks folder also contains WindowCost.lean and WindowGap.lean. These isolate list inequalities, transfer of the support line, concavity and rounding. Long finite tests and partial formal checks leave the passage to limits and the dimension assertions for independent review.
