# 20 · Fixed constants in the approximation of successive minima

The first theorem applies without a regularity assumption on the tolerance. It covers every planar template and higher-dimensional templates satisfying the stated pair condition. The inverse theorem imposes sublinear displacement from the diagonal as well. The last proposition compares the propagated formula with the instantaneous calculation in draft 17.

## Tests

Use Python 3 with assertions enabled in this directory.

```
python obstacles.py --height 6 --random 80000
python schedule.py --max-d 62 --all-rows 23
python pairs.py --max-d 57
```

The first test enumerates every nonnegative integer obstacle bounded by the tent at its integer times through height six. It then generates random paths with several tents. Each time it compares an interval-union implementation with a separate optimizer on a grid of half-steps and checks forced vertices. This is a finite comparison.

The main schedule.py test uses two full periods, collars, unequal tents and diagonal bridges. It checks every starting multiplicity pattern up to the specified threshold and both reflected shapes. It computes strict prefix derivatives and checks joins independently through the script in 17-Matrices.

The optional pairs.py check concerns an earlier version of the construction using fewer simultaneous pairs in odd dimension. It uses the supporting scripts in 17-Matrices and 19-Profiles. It builds a short instance with one complete rotation per outer piece, retains the transitions and inserts unequal tents. It checks all linear pieces and both reflected shapes in rational arithmetic. The exact ideal period average before the discarded times is also checked. It does not test the infinite schedule.

Obstacles.lean in the shared checks directory proves statements about the distance to the set of allowable zeros, using explicit assumptions. None of the checks certifies the variational principle or all limit arguments.
