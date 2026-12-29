# Verification boundaries

## Earlier strict inequality

The original twelve Lean files in bhv_direct/lean were rebuilt in isolation against Mathlib d13f23b723b8a846827a245b89c10fc7d3f11612 and Lean 4.34.1. The proof of Direct.bhv for one fixed prime passed the axiom check and a fresh kernel replay. The transcript in ../checks/original-bhv-replay.log includes hashes of all twelve inputs. The output of the final theorem is the Hausdorff dimension of the set where the ordinary exponent is strictly below that single mixed exponent. The argument for prescribed exponents in this project has a different construction.

## New formal work

From the lean folder run the following command using an existing prebuilt checkout of the pinned revision.

    python check.py --mathlib PATH_TO_PREBUILT_MATHLIB --fresh
    python check.py --mathlib PATH_TO_PREBUILT_MATHLIB --fresh Products Critical Covering SharpUpper
    python check.py --mathlib PATH_TO_PREBUILT_MATHLIB --fresh Regular

The check uses that checkout's dependency artifacts and compiles the new files in order with warnings treated as errors. It then asks Lean's kernel checker to replay FiniteSieve and its transitive dependencies from a fresh environment. The recorded run is lean/replay.log. The four exported checks report only propext, Classical.choice and Quot.sound.

| Lean declaration | Mathematical content |
|---|---|
| ExactMixed.determinant_count | Any finite collection of pairs with 0 ≤ j < M and 0 < abs(qj − Mz) ≤ H has at most 2H elements. |
| ExactMixed.off_diagonal | A union over grids has mass at most 6 q ρ A B, assuming a per-cell mass estimate A min(1,ρ/L), centers within 2L of their grid fractions and total grid denominator sum at most B. |
| ExactMixed.finite_prime_sum | For any finite set S of primes and s < −1 the series of q_S q^s converges. |
| ExactMixed.eventual_exclusion | For one S and one ε > 0, under the stated local mass bound and A B ≤ q^(ε/2) eventually, almost every point eventually has zero determinant for every grid coincidence within radius q_S q^(−2−ε). |

In the first manuscript set B equal to the sum of grid denominators at the level selected by q. It is at most 4 Q R = 1/d. The cell hypothesis holds with A = 3 C_n C_(n+1) d_n / L_(n−1) by the next-level mass estimate. Thus A B ≤ 3 Q_n^(1/n) ≤ 3 q^(4/n), eventually bounded by q^(ε/2). The active levels can be filled arbitrarily at finitely many small q. The output is equality of fractions after removing the off-diagonal events. Reducedness identifies the denominators. This paragraph describes the bridge to the written proof.

## The upper bound and additional checks

The second command compiles four further modules, then replays each from a fresh environment. In the recorded sessions the modules were run separately, Covering before SharpUpper. The same three foundational axioms were reported for the audited declarations. Keep the two commands in order for a clean build.

| Module and evidence | What it proves |
|---|---|
| [Covering](lean/Covering.lean) · [replay](lean/covering-replay.log) | ExactMixed.Covering.dyadic_bound bounds the dimension of a limsup of rational grids with denominators divisible by P(n) ≥ 2^(nB). The input radii are 2^(−n(1+a)). |
| [SharpUpper](lean/SharpUpper.lean) · [replay](lean/sharp-replay.log) | ExactMixed.Upper.exact_upper gives the sharp upper estimate at a single prime for positive gap, ordinary exponent at most t and mixed exponent at least t+δ. ExactMixed.Upper.joint_upper proves the all-prime Hausdorff upper bound on [0,1], including all-zero gaps, gaps of one and a supremum that is never attained. |
| [Critical](lean/Critical.lean) · [replay](lean/critical-replay.log) | ExactMixed.Critical.critical_mass derives infinite critical Hausdorff measure and the dimension lower bound for any set of mass one under the hypotheses of Critical.Data. |
| [Products](lean/Products.lean) · [replay](lean/products-replay.log) | ExactMixed.Products.programs_iff proves equivalence of the finite-subset constraints and the existence of supporting affine functions under monotonicity and g(∅)=0. The hidden_upper and hidden_lower theorems check both sides of the 1/r threshold. score_decreases checks the objective including the Fourier parameter. |

The formal set joint uses all positive denominators q ≥ 2, natural numerators from zero to q and the radius w(q) q^(−1−v). The weight is one or p raised to the p-adic valuation of q. Exact means the test occurs at unbounded denominators for every smaller real exponent and fails to do so for every larger one. On [0,1] a nearest numerator is always allowed, so these conditions give precisely the two limsups used in the paper. Rationals cannot have finite ordinary exponent. The supremum is expressed as IsLUB of the prime-indexed gaps. These translations of notation, the reduction of arbitrary intervals by integer translation, and the partial-prime corollary are in prose.

In Critical.Data index n labels a parent. Its C n and d n correspond to C_(n+1) and d_(n+1) in the paper. The one-child inequality at level n supplies n m C_(n+1) ≤ L_n^s. The scale inequality of the next level gives n C_(n+1) d_(n+1) / L_n ≤ L_(n+1)^s. The local interval estimate applies to a set of bounded diameter by enclosing it in an interval. An empty intersection permits m = 0. No existence of these data is assumed in the formal upper bound.

The Lean files do not construct the Cantor measure, derive its mass bounds or assemble the lower bound for the joint set. The Fourier and packing conclusions remain written proofs. Kernel replay does not assess priority or independently referee the prose.

## Finite observations

The adjacent calculator implements the finite-data theorem of the Fourier companion. At θ = 1 it gives Hausdorff dimension. At θ = 0 it gives Fourier dimension for full mass on the exact set. The weights and observations in its JSON input may be rational strings. Column labels are arbitrary distinct primes in a fixed order.

    python finite_profiles.py
    python finite_profiles.py '[[[0,"2/3"],1],[["1/2",1],"4/3"]]'
    python check_profiles.py --cases 10000

When using Windows PowerShell with legacy native argument handling, pass the second example directly to the Python function to preserve the quote characters.

    python -c "import finite_profiles as f; print(f.solve([((0,'2/3'),1),(('1/2',1),'4/3')]).segments())"

The solver enumerates vertices by exact rational elimination. The second example gives (1+θ)/3 up to 4/5 and 3θ/4 afterwards. The control implementation uses SciPy's floating-point HiGHS solver with transformed variables. The recorded check compared 10,000 seeded systems, of which 8,762 were feasible, with an absolute tolerance of 10^(-8). It also checked 980 instances of the all-prime formula on two coordinates, impossible inputs and endpoint examples. These finite computations cannot prove the spectrum or the realization theorem.

The test below compares the specialized subset program with the unrestricted weighted solver using rational arithmetic. The [run](check_subsets.log) covered 1,331 two-prime systems (381 feasible) and 3,000 three-prime systems (2,372 feasible), including checks at and above the hidden-gain threshold.

    python check_subsets.py --trials 3000

## Questions for a referee

1. Does the count of distinct reduced centers remain uniform over all parents when the set of primes grows? The proof allows the constants to depend on the predetermined supports at the current and next levels.
2. Does every unwanted exceptional subsequence force one fixed finite-prime test? A strict inequality in the product topology and one finite subsum are essential.
3. In the gap corollary the ordinary exponent and the position of the witness both vary with x. The proof now applies the variable-limit lemma. An ordinary approximation approaching exponent one at the mixed subsequence would be an unjustified extra assumption.
4. Is the critical measure argument valid when the supremum of the prime gaps is not attained? The perturbation is performed separately at every step before the scale is chosen.
5. For the weighted characterization, the allowed weights tend to zero. The all-ones vector is excluded because total prime mass can escape in the product topology.

## Two further written consequences

The finite-difference test in Section 6 eliminates the need to identify an optimizing affine support when testing a candidate dimension. The Fourier paper gives its extension to the whole moment spectrum. In Section 7 the critical-gauge argument strengthens the power-gauge result. The estimate uses a different strict exponent at each stage. The gauge in the final version uses the infimum of h(v)/v over **0 < v ≤ u**, multiplied by u. Earlier snapshots used the wrong direction for the infimum. This matters for oscillating gauges.

[Regular.lean](lean/Regular.lean) and its [fresh replay](lean/Regular-replay.log) verify that the minorant stays below h and is nondecreasing for a nonnegative nondecreasing h, that its ratio to u is nonincreasing, and that it preserves every lower linear bound valid down to scale zero. The passage to Hausdorff covers, the oscillating-gauge criterion and the finite-difference characterization remain written arguments.

The root script verify_evidence.py checks the recorded source digests and replay transcripts, including the seven new source files here. In this workspace, run python verify_evidence.py --workspace ../../.. from the collection root to include the 14 earlier source digests. The script does not invoke the kernel.
