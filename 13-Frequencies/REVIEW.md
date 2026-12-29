# Excursion frequencies and dimension

[Paper](Excursion-Laws.pdf) · [LaTeX](Excursion-Laws.tex) · [Related general theorem](../12-Dimension/Trajectory-Dimension.pdf)

## The question

For an irrational real direction, prescribe both the ordinary approximation exponent and the empirical distribution of the log ratio of the two log successive minima. The observation parameter is the logarithm of the body parameter. In higher dimensions the first d minus one coordinates must agree asymptotically after normalization. The formula treats a single law or a compact connected family of limiting laws. A large depth need not have positive limiting frequency.

The paper supplies its own upper-bound argument from [the published variational principle](https://arxiv.org/abs/1901.06602). Its dimension calculation does not assume the classification in either new trajectory paper.

## Review priorities

1. Check the compactification at infinite depth, the description of finite excursions via convexity across the last gap, and the exclusion of one-sided infinite excursions under a stationary law.
2. The length mixture uses the proportion of time in excursions, not the distribution of lengths among starts. Multiplication by the length is essential.
3. At a diagonal time, the normalized average of the contraction rate is at least (d−1)/d. The truncated potential makes it possible to sum the cost of infinitely many short excursions, without assuming the untruncated logarithm has a finite expectation.
4. The construction groups consecutive equal excursions, inserting diagonal time to restore a lower bound before the next one. Check zero diagonal mass, equality in the budget, the extra excursions that enforce the exact limsup and the long sparse diagonal intervals needed for packing dimension.
5. The limiting exponent 3 in the real example uses the convention |q y − p| ≤ X^(-w) with q ≤ X. The usual irrationality exponent in a direct rational approximation inequality is one larger.

## Checks

    python 13-Frequencies/check_excursions.py --cases 20000
    python 13-Frequencies/law_bounds.py

The [periodic check](check_excursions.py) starts from raw heights and computes the periodic contraction integral. The [run](check_excursions.log) checks 130,365 excursions in 20,000 words, including 1,634 tight cost bounds. It uses exact fractions for the balance and duration-product identities.

The [calculator](law_bounds.py) works with rational weights and rational exponentials of lengths. In the directory of this manuscript one may use

    from law_bounds import bound
    lo, hi = bound(2, 4, [{1: "1/4", 3: "3/8", 4: "3/8"}], bits=40)
    print(lo, hi)

The key 1 is the point mass at zero. Key r greater than one is the uniform law from zero through log r. A list with several dictionaries prescribes their convex hull. See the [example intervals](law_bounds.log). All comparisons in the enclosure use rational arithmetic. The calculations do not certify the dimension argument. There is no Lean proof for this paper.
