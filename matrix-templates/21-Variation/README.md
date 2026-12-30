# 21 · The variation cost of a dimension curve

The input is a list of increasing positive thresholds. Readings are normalized to [0,1] as in the draft. The last theorem explains the rescaling for rectangular matrices under the pair condition.

## Using the solver

Run with Python 3, assertions enabled, and 18-Windows alongside this directory. The programs use only the standard library. Fractions in JSON may be entered as strings.

```
python cost.py one.json
python cost.py two.json
python cost.py cheaper.json
```

The example results are included. For a common row, cost.py prints a forward-scan decomposition and an independent primal-dual certificate. For two rows it returns one program per active face. Prices refer to the planar normalization. Dual coordinates correspond to the upper rows, negated lower rows and the two probability-sum constraints, in that order. The selected face is enforced by replacing the opposite bound with its equality value. The simplex maximizes the negative of the price.

## Reproducing the larger checks

```
python cost.py --max-n 7 --den 7 --trials 1700
python cones.py --half 5 --choices 3 --trials 50000
```

The first command compares the scan, its reconstructed mixture and direct simplex optimization. Additional random instances use face constraints. The second partitions the constant axis for finite contact sets at every crossing of affine endpoints and radii, comparing the ratio with its variation bound and testing the finite price. Variation.lean checks the intercept inequality and a cumulative finite bound with explicit hypotheses.

The tests do not certify the limiting arguments, the propagated-gap input in draft 20 or the variational principle. Review those dependencies before relying on the dimension claims.
