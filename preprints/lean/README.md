# What the Lean files establish

Reproduction uses Lean 4.34.1 with Mathlib at commit d13f23b723b8a846827a245b89c10fc7d3f11612. The accompanying check.py compiles each selected module with warnings treated as errors and calls the Lean kernel checker in fresh mode. The parent directory lists SHA-256 digests of the sources. The files cover selected implications. The manuscripts still require independent review.

## Additional checks for the revised papers

| Module | papers | Formal statement and remaining hypotheses |
|---|---|---|
| SignCut | 54 | Four continued-fraction children at exponent 3/4 have a sum of weights above one using explicit rational comparisons. The pressure and ergodic arguments are written. |
| CutInterval | 54 | A feasible outer pair of digits forces the intermediate digit to admit every tail, assuming the prior allowed tails form an interval. The two-child cost has a uniform strict upper bound. |
| TranslateHeight | 54 | The arithmetic inequality for the greatest common divisors in the pairwise comparison of rational translates. The reduction of approximants and dimension argument are written. |
| BoundaryResponse | 56, 58, 59, 60 | Inequality directions for signed costs, the estimate on the marker strip, scale and exponent arithmetic, and absorption of comparison errors. No pressure or mixing theorem is assumed proved by these checks. |
| GreedyVisits | 58, 59, 60 | For arbitrary Boolean records and a positive skip length, the number of selected indices is no more than the number of hits. The latter is at most the skip length times the number selected plus the two margins. |
| JointErosion | 60 | For compact joint targets and continuous perturbations including the identity, the two separate universal tests give the same condition as the joint test. The two one-coordinate measure inequalities imply the product inequality, using the product measure formula on compact sections. The hypotheses include the one-coordinate inequalities. |
| TargetVolume | 58 | An outer measure is bounded by the integral of a measurable majorant. The universal fibre condition is controlled by a product measure after taking a measurable envelope. A lower multiplicity of tube indicators and bounds on their individual measures imply the aggregate volume inequality. The mixing and geometric multiplicity inputs remain written. |
| VariableCoding | 56, 59, 60 | For a tree of finite generations with disjoint families of children, a local doubling of weight implies a lower bound at some common integer finishing time. It allows arbitrary dependence on the past. The orbit construction must supply the weight and separation hypotheses. |
| SpeedBand | 34 | The signed prefix has an exact pointwise defect, and its finite weighted sum satisfies an error bound when masses are within a prescribed tolerance of a common band. |
| FirstDeficit | 34 | For nondecreasing capacities on an arbitrary finite ordered time grid, if a deficit larger than ε rules out later excess above the same capacity by more than ε, some signed prefix approximates the cost to within ε times the duration. |
| RationalArms | 65 | The two appended digits separate the two displacement signs. The height margin dominates one extra incoming term after reflection. Perturbing the argument of a bounded reciprocal has a one-sided error bound. |
| ShortArms | 58, 65 | Packing of disjoint ordered intervals, including the factor 19. The scalar end cost and the central block removal cost are below one half assuming the bounds on the geometric ratios and the zeta tail. The independent Python checker also verifies those bounds. |
| CappedEntropy | 67 | The capped coefficient at p+1 is strictly below twice the unrestricted coefficient at p for p=2,3,4 and all real p≥5. The strict descendant estimate assumes the original simplex inequality. |
| OffsetRange | 67 | The logarithmic response scales by a linear correction. When an interval meets both signs, the supporting tangent or truncated chord dominates after normalizing the upper endpoint to one. The two-point mixture attains the chord. The equation for u is a hypothesis. |
| CubeTruncation | 67 | For arbitrary joint weights, two centered second moments control the deleted mass, and a lower bound on squared entries bounds the surviving support. Comparing two minima at each optimizer gives a pair of inequalities. The input variance and prime estimates remain written. |

## Run

Use the supplied script in the folder containing the Lean sources. Point --mathlib at an existing checkout of the pinned Mathlib revision with its build artifacts and dependencies. For example, with the appropriate path to that checkout, run

~~~text
python check.py --fresh --mathlib PATH_TO_MATHLIB JointErosion TargetVolume VariableCoding
~~~
