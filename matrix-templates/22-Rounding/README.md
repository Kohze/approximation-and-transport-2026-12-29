# 22 · Rounding templates while preserving cumulative contraction

The main comparison tests a proposed cumulative score on every interval. One fixed time mesh and one fixed height mesh suffice for a given rectangular shape. The one-direction variant also tracks individual moving groups by sampling regular levels. Its proof uses an integral flow. The last theorem uses an infinite schedule of finite tests and does not give a general terminating algorithm.

## Reproduce the checks

Use Python 3.11 or later with assertions enabled in this folder. Keep the 17-Matrices and 19-Profiles folders alongside it.

```
python rounding.py --rounds 18 --max-d 10 --time 191
python crossings.py --size 13 --trials 16000
python strips.py --trials 1450 --max-d 21
```

* The first test constructs a shifted integer hull on exact rational paths. It splits at actual events to avoid traversing a very fine common time grid. Its source paths deliberately have substantial separation.
* The second puts binary cycles so close that their order changes. It exercises sorting, joins, crossings, merges and splits.
* The third uses bipartite matching on the unit slots of each label's cumulative mass. Each mandatory slot is filled first. Further augmentation fills all strips while leaving all mandatory slots occupied. The checker verifies the prefix discrepancies, admissibility and label sequence of the new path.

See the logs for seeds and counts. In the sibling checks directory, Tracking.lean concerns the scalar discrete tracking argument, assuming the one-step and interval comparisons. The geometric and infinite-path arguments still need review.
