# 66 · Joint Lagrange ratios and approximation in congruence classes

**Robin Gounder** (Vaionex Corporation) and **Samuel Schmidt** (Vaionex Corporation and Cornell University)

Correspondence · robin@vaionex.com

[Manuscript](Joint-Ratios.pdf) · [LaTeX](Joint-Ratios.tex)

## Proposed results

A finite family of rational fractional linear transformations determines a finite array of weights on projective residue classes. Theorem 1 characterizes the ratio vectors attained by a single badly approximable number. At a fixed sufficiently high value of the original constant the paper gives the exact Hausdorff and packing dimension and its large-height expansion. The expansion is uniform in the modulus for profiles bounded away from zero. The [single transformation result](https://arxiv.org/abs/2606.22229) is due to Erazo and Moreira.

Section 2 also treats countable families with a positive lower bound on the ratio divided by the primitive determinant. The inverse formula is valid without that assumption. The proof of the dimension formula uses no result from another draft in this collection. The uniform expansion uses the [congruence expansion theorem, Corollary 2.13](https://arxiv.org/abs/1105.2389).

## Review priorities

1. Check that the common divisor used for the transformed approximation error can be read modulo the primitive determinant. In the inverse problem check the factorial sequence at every fixed coarser modulus.
2. Check the starting state when cutting a word and the order of the matrix factors in the operator. In the centered test the threshold is known after fixing the preceding digits.
3. Check that the finite words safe for arbitrary extension carry enough mass along a subsequence and that strict increase works also on refinement. The infinite construction spends the small dimension surplus at each stage on the next opening and incomplete blocks.
4. Check the three length-two words used to obtain contraction on the orthogonal complement of the determinant cosets and the separate contribution of the sign eigenvalue.
5. The proof gives an absolute large threshold without computing its value. No assertion is made for all low fixed levels.

## Reproduction

Use Python 3.11 with assertions enabled and a separate output path. The full tests are much longer than their default examples.

```
python ratios.py --full --out ratios-replay.json
python words.py --full --workers 5 --out words-replay.json
```

[Ratio computation](ratios.py) · [Results](ratios.json) · [Finite word computation](words.py) · [Results](words.json)

The ratio test checks 1,286,971 projective kernel evaluations at moduli through 96, 538,839 prime-box vectors and 1,062,409 input profiles. The word test checks 8,235,430 state and word combinations and 296,207 centered witnesses. These counts describe the finite loops in the programs.

[Formal algebra](../checks/RatioCriterion.lean) · [Fresh kernel replay](../checks/RatioCriterion.log)

## AI disclosure

OpenAI Codex helped develop and write the proofs, prepare the programs and formalize the algebraic maximum criterion and prime example. The Lean module takes the weights as given. The realization, dimension estimates and novelty require independent review.
