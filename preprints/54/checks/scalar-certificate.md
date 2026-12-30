# Finite bounds for the scalar level sets in paper 54

These tests use ordinary absolute values. All numerators below have denominator 65536. The computation encloses the local Hausdorff and packing dimensions. The inequalities for the weak sublevels use only the continued fraction formula, elementary coverings and the finite checks. The identification with the joint exact sets uses the written proof of Theorem 5 in the revised paper. This is a reproducible integer verification, separate from the Lean modules.

| Height or pair of heights | Radius | Lower numerator | Upper numerator | Files |
|---|---:|---:|---:|---|
| 6 | 4 | 53347 | 53409 | level-6-4.json |
| 7 | 4 | 55902 | 55933 | level-7-4.json |
| 8 | 3 | 57565 | 57628 | level-8-3.json |
| K(x) = 12 and K(x+1/2) = 14 | 2 | 58263 | 58522 | pair-2.json |

## Reproducing the bounds

Use Python 3.11 or later with NumPy and SciPy installed. Run with assertions enabled in a clean output directory containing the scripts. The radius four calculation at height seven is the largest run. At lower memory choose radius three for that height. That produces a wider enclosure.

~~~text
python verify_scalar.py 6 4
python verify_scalar.py 7 4
python verify_scalar.py 8 3
python verify_pair.py 2
python class_heights.py
~~~

The last script checks the interval ratios in the restricted Hall sum by rational enclosures for the square root of two. It checks state generation for all moduli up to 64 and optimal divisor ratios for all moduli through 128, reducing from general j to j = 0 by the bijection (p,q) ↦ (p+jq,q). These finite checks support the general proof.

## State space

For the single level write T for the target. For the pair write y = 2x. Before reading a digit, the state consists of the previous two convergent columns modulo two in their natural order. The sign is immaterial for these targets. A column is encoded by 2p+q on the representatives 0 and 1. The two columns a,b are distinct and nonzero. A new digit t sends them to b,a+(t mod 2)b in the vector space of two-bit columns. The threshold is attached to b and equals

$$
\min\left(\frac{24}{\gcd(p,2)^2},\frac{28}{\gcd(p+q,2)^2}\right)
$$

by the exact reduction of translated fractions in Corollary 6. Thus columns 1,2,3 have thresholds 6,24,7. Every state is accessible by a finite prefix, including after prescribing an initial interval. Indeed the digits one and two generate the whole group here, as can also be checked by listing the six ordered pairs. Initial sign is immaterial.

A digit at a sufficiently late position lies between one and its local integer threshold T minus one on the weak sublevel. Indeed all digits are eventually bounded from the height bound, so both tails are bounded below by a uniform positive number. A digit at least T infinitely often violates the weak limsup bound.

## Lower and upper graphs

A vertex stores the last 2R digits. In the two-column calculation it also stores the state immediately after these digits. For each of the six possible initial states enumerate all allowed words by the preceding digit bound, retaining the terminal state. Inverting the column permutations recovers the initial state uniquely. Append one digit and drop the first. The resulting edge sees R digits on each side of the middle position. In the two-column case invert the R−1 last steps of the stored word to reach the state just after the middle digit. Its first column determines the threshold there.

If the middle digit is at most T−2, both graphs retain the edge. For bounded digits at late positions each tail stays bounded away from one. Otherwise the digit is T−1. Compute the ranges of the two adjacent tails by applying their R-digit maps to [0,1], reading outwards. These rational endpoints are exact. The upper graph retains the edge when the sum of the two minima is at most one. A rejected edge forces a positive excess, and there are only finitely many edges. Thus every point satisfying the weak sublevel follows the upper graph eventually. The lower graph retains this edge only when the sum of the two maxima is strictly below one. Every infinite path on the lower graph then satisfies the weak sublevel, even strict eventual avoidance. Exit pruning on the upper side is verified by checking that the zero-weight vertices have no edges to positive vertices and that repeated deletion of terminal vertices empties the remaining zero-weight graph. On the lower side an arbitrary subset with verified positive outgoing weight suffices.

## Directed arithmetic and dimension

For a prefix w and appended digit a the cylinder length ratio is

$$
p_a(r)=\frac{1+r}{(a+r)(a+1+r)},\qquad r=[0;\operatorname{reverse}(w)] .
$$

The reversed stored word encloses r in a rational interval. The derivative has the sign of a²−a−1−2r−r². Use endpoint extrema and also the internal maximum 3−2√2 for a=2 if its critical point is in the interval.

Let s be the proposed numerator divided by 65536. The script proposes an integer vector v from sparse floating point iterations. These iterations are disposable. Each row is recomputed using integer endpoints, a grid with denominator 10^14, and sixteen successive directed square roots and directed products for the selected binary places of s. Integer floor square roots applied to n or to n−1 followed by adding one give the lower or upper square root as appropriate. All rounded quantities are positive. The resulting componentwise tests are strict. The JSON files record the minimum integer gap, size and digest of the proposed vector. Different platforms may propose different vectors. Every vector has to pass the same inequalities.

In the upper graph, for every positive state i the sum over retained edges i → j of upper bounds on p_a(r)^s times v_j is less than v_i. There are finitely many states, so by iteration the s-cost of cylinders at depth n is bounded by a constant times a geometric sequence. The prefix entering the graph is fixed. Stopping at scale ρ gives a total s-cost bounded independently of ρ by summing the depth bounds. Each stopped cylinder has length at least a constant times ρ. This gives upper box dimension at most s for each fixed prefix, hence packing dimension at most s by countable stability.

For the lower graph the reverse strict inequality holds with lower weights. Choose probabilities proportional to those lower weights times v_j. Multiplying along paths telescopes the v-ratios. Thus each cylinder has mass at most a constant times its length to the power s. Different outgoing digits are distinct branches. Stopping at interval scale bounds interval mass by the same power up to a fixed factor, giving Hausdorff dimension at least s. The finite prefix used to access a given initial state does not affect the dimension.

## Independent realization for the single levels

There is a direct lower construction for the strict single levels with either or both extremal signs. The single-level verifier checks that every retained lower state can return to the all-two vertex, which has a self-loop. Use a fixed common return length by padding with that loop. At stage j take j² random path steps, return, adjust parity with a two if necessary, and insert a central T−1. On the left place 2j ones followed by a two, reading outwards, and on the right place a two, 2j−1 ones and a two, reading outwards. Both tails are strictly below their limits because an even-length prefix is followed by two in place of one. Their limits [0;1,1,…] and [0;2,1,1,…] sum to one. The central height thus approaches T strictly from below. Append 2R twos to reset the state. Begin at a large stage and choose the parity to cycle through the desired signs.

Every ordinary centre needing a window has its complete window before the subsequent insertion, since the return ends in 2R twos. The only other new digits are ones and twos. Ordinary centres stay uniformly below T by finite strict window bounds and the uniform digit bound. The prescribed pieces have zero asymptotic density, also during each insertion. The telescoping constants arise at most once per stage. The loss is therefore exp(o(n)) on length n cylinders, while the cylinders shrink exponentially. Taking every exponent below s and applying the interval argument proves the same lower dimension for strict prescribed signs. This argument does not use either companion manuscript.


## Direct translated-fraction check

Run `python direct_pairs.py` for a separate, exact finite check. The program builds finite prefixes with assigned congruence columns, both signs, and translation heights, including ratios at the two boundary values. It evaluates the resulting rational numbers by integer recurrences, translates the rational numbers directly, and independently computes their translated continued fractions by the Euclidean algorithm. All 468 marked occurrences passed the direction and error tests in 15 runs (some repeated as regression controls). Of 462,796 transformed source convergents, all 91,062 whose translated heights exceeded two appeared as convergents of the corresponding translated rational. Terminal rational equalities are excluded. This probes the mechanism on finite words. The estimates on infinite tails are mathematical arguments in the paper.
