# 61 · Arithmetic and summability of the dimension expansion for bounded continued fractions

[Manuscript](Digit-Arithmetic.pdf) · [LaTeX](Digit-Arithmetic.tex)

A proposed arithmetic evaluation of the bounded-digit dimension expansion of Das, Fishman, Simmons and Urbański. The draft gives a closed formula for the second constant, evaluates five logarithmic diagonals in zeta data and proposes Borel summability after regrouping, with an exponential truncation bound for the original series. The existence of the expansion and the leading diagonal were already proved in [Theorem 1.1 and Appendix A of the earlier work](https://arxiv.org/abs/2007.10554). This manuscript can be read independently of the companion drafts.

## Review priorities

1. Check both expansions of every interior rational and the two exceptional words at denominator one. The series in Section 3 is absolutely convergent after grouping by denominator.
2. Check the normalization of all minors by the same single pole. The first pair of two-row minors matters at fourth order. Check the coefficient multiplying the arithmetic moment on the sixth logarithmic diagonal.
3. Check uniform holomorphy in the complex sector, the implicit root estimates with a truncation-dependent radius and the Laplace contour in Section 7. The Borel statement treats the indicated logarithmic variable as independent.
4. Check the derivative contraction, the transfer equation and the conversion from its Taylor coefficient to the arithmetic moment. The polynomial checks use interval arithmetic. The comparisons in negative.py and sixth.py use floating point arithmetic.

## Checks

With python-flint 0.9.0 and mpmath 1.3.0 installed, run the following in this directory with assertions enabled.

```
python digits.py 154 39 100 1000 10000 100000 1000000 10000000 100000000 1000000000
python digits.py 224 59 10000000 100000000 1000000000
python digits.py 239 63 1000000000
python negative.py
python sixth.py
python moment.py
```

The programs write the corresponding JSON files. [DigitArithmetic.lean](../checks/DigitArithmetic.lean) checks selected algebraic implications. There is no full formal verification of the analytic proofs.

Prepared with OpenAI Codex. The results and their priority require independent review.
