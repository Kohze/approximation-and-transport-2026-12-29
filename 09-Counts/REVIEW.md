# Counting on prime-divisible grids

[Manuscript](Prime-Grids.pdf) · [LaTeX](Prime-Grids.tex) · [Follow-up on limiting measures](../10-Limits/All-Limits.pdf)

## Main questions for a referee

1. **Universal return.** The proof uses nested divisibility, bounded quotients of consecutive grids and comparable adjacent scales. These conditions are obtained from finite support, without a Diophantine assumption on the irrational. The determinant argument gives a subsequence for each test. The complete cluster set follows by a diagonal argument.
2. **The profile.** Check the least lift through a forced divisor, the maximization at the balanced scale and the coordinatewise limit when mass escapes to larger primes. The profile uses the norm topology on the directions, while the convergence of exceptional marks uses the product topology. Interchanging them can change the range argument.
3. **Critical behavior.** Confirm the two implications involving the logarithmically rescaled excess in the subsection on the critical criterion. The proof needs the denominator scale comparable to the test scale on every bounded subsequence of the controlling minimum. The unrestricted count on all rectangles is a stronger observable than the count in one box.
4. **Prescribing a relative Gδ set.** The uncountable conclusion requires strict Lipschitz inequalities between distinct directions in the critical domain. The countable result gives the sharp oriented compatibility condition without that assumption. In the compact layer argument check any fixed direction against all earlier stages, each of which can have infinitely many layers.
5. **Construction.** The proof of the dimension assertion includes the variable-limit bound and a version of the construction in [Exact ordinary and mixed approximation at all primes](../01-Mixed/Exact-Mixed.pdf). In particular the countable exceptional-event sieve is done once for each measure. Its conclusion then controls all the critical tests on a single full measure set.
6. **General cover criterion and the axes.** For the converse test exhaust the critical domain slowly enough to retain room below the upper bound. Only finitely many balls are used for each denominator. On the axes a point close to a given point b either lies on the segment from b to the target or has b between it and the target. This dichotomy in the sum norm removes the strictness assumption there. The proof does not extend that dichotomy to the whole simplex.
7. **Gauge correction.** The final argument regularizes using scales no larger than the testing length. An earlier draft reversed the interval. See the [formal monotonicity check](../01-Mixed/lean/Regular.lean). The oscillating-gauge corollary tests a single gauge at a time.
8. **Finite observations.** The final Fourier corollary invokes the separate [Fourier spectra paper](../02-Fourier/Fourier-Mixed.pdf). The Hausdorff dimension proposition does not use it. A weighted contact of value one requires no positive cone.

## Formal verification

[Return.lean](lean/Return.lean) · [Fresh replay](lean/Return-replay.log)

The integer determinant estimate and the resulting infinitely many returns are proved for general nested integer multipliers and comparable positive adjacent scales. Irrationality is stated as exclusion of rational equalities. The predicate Short uses positive first integer and the two component inequalities separately.

[Cones.lean](lean/Cones.lean) · [Fresh replay](lean/Cones-replay.log)

The module verifies the balanced scalar optimization including the error for rounding the scale, the conversion to cone parameters and the abstract envelope characterization. The abstract input includes the metric inequalities. Passing from actual rational approximations to this envelope, asymptotic counts and the dimension conclusions remain written mathematics.

Run from the collection root with the pinned checkout described in the [verification note](../01-Mixed/VERIFICATION.md).

    python 01-Mixed/lean/check.py --source 09-Counts/lean --fresh Return
    python 01-Mixed/lean/check.py --source 09-Counts/lean --fresh Cones

## Computation

    python 09-Counts/check_grids.py --cases 40000
    python 09-Counts/profile_data.py
    python 09-Counts/check_data.py --cases 4000

The [integer and rational checks](check_grids.log) enumerated 12,644,734 direct grid denominators and 70,335,521 denominators in the lifted formulation. They also compared 349,904 score values and 3,734,954 residue classes on determinant lines. Rational inputs here test finite identities. They are outside the irrationality hypothesis of the infinite return theorem.

The [exact solver](profile_data.py) accepts rational strings, integers or fractions on a common list of prime coordinates. It enumerates vertices and is intended for small cases. It imports the exact linear algebra from the first paper. Its output has the same optimum and segments methods. The following illustrates a measured origin value and one mixed order.

    from profile_data import solve
    result = solve([((1, 0), "3/2")], [((0, 0), "1/10")])
    print(result.segments())

The resulting spectrum is 13/20 + θ/8. The [comparison program](check_data.py) instead enumerates signs in transformed mark variables and uses SciPy's HiGHS solver. On [4,000 systems](check_data.log), 2,676 feasible, the maximum difference was about 2.11 × 10⁻¹⁵. It also checks the no-grid specialization against the original exact solver. No numerical experiment certifies the infinite statements.
