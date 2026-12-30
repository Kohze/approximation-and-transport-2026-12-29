# 17 · Dimensions of individual template classes

Read Template-Classes.pdf. The main claim evaluates the variational optimization by sorting within blocks separated at a prescribed gap scale. Theorem 11 relaxes the regularity of the tolerance. The text uses the arXiv numbering of the cited works.

## Reproduce the local checks

Run in this directory with Python 3 and assertions enabled.

```
python bridge.py --side 17 --exits 10
python patches.py --rounds 120 --size 10 --steps 96
python short_loss.py
```

The first command enumerates normalized integer rows, checking the level construction, and tests random independent endpoints. The second generates legal rational paths by pooling velocities, also testing separated pairs with different periods. It uses exact arithmetic, including intersections of gap graphs with both thresholds. At a fixed sequence of cells it bounds the total exceptional duration. It does not check every possible subinterval one by one. The third gives a four-coordinate example where the replacement loses score on a single short piece. The integral with the stated error survives.

See ../checks/Level.lean for a formal proof about the clamped row. These checks do not certify the dimension formulas, the input variational principle or novelty. The source and a run transcript for each test are included.
