# Critical directions on prime-divisible grids

**Two research drafts · 29 December 2026 · 23 pages**

These are follow-ups to [draft 09 in the immutable release](https://github.com/Kohze/approximation-and-transport-2026-12-29/blob/v1.0.0/09-Counts/Prime-Grids.pdf). Prepared with OpenAI Codex. Both contain proposed results and written proofs. Independent proof checking and a systematic novelty review remain outstanding.

## Where to start

Read [draft 16](16-Critical/Critical-Directions.pdf) first for the classification and counterexamples. Read [draft 15](15-Gauges/Simultaneous-Failures.pdf) first to check the arithmetic estimates. Draft 15 includes its own proof of the counting criterion. Draft 16 uses that criterion and the construction of draft 15.

A direction is a list of weights on primes. Each weight controls how much divisibility to impose when counting rational approximations. At a critical scale one can ask for the expected count in every fixed window, or for a subsequence on which every compact window away from the origin becomes empty. These two alternatives need not exhaust all behaviours.

| Question | Proposed answer | Location |
|---|---|---|
| What changes when one number has to fail in a continuum of directions? | The dimension stays at $1-C$ for regular targets. A logarithmic divisor changes the Hausdorff measure test. | 15, Theorems 1 and 5 |
| Can one replace positive $D$-measure by dimension $D$? | The test changes, even for equal sets of failed counts and empty subsequences. | 15, Theorem 6 |
| For the paired-prime profiles, when can a product prescribe emptiness with full counts everywhere else? | All factors must be $G_\delta$, and all but at most one must also be $F_\sigma$. These conditions suffice. | 16, Theorem 1 |
| Does dropping full counts elsewhere help? | Two irrationality restrictions become possible. Adding a third unrestricted factor makes them impossible again. | 16, Theorems 1 and 2 |
| Can uncountable sets of dimension zero produce different answers? | Yes. For the regular families in Theorem 2 the criterion is divergence of $\int_0^{1/2}h(r)\,dr/r$. For $h(r)=(\log(1/r))^{-\alpha}$ the threshold is $\alpha=1$, inclusive. | 16, Sections 5.1–5.8 |
| What survives without a regular mass function? | In the two specified families, dimension $1/2$ is equivalent to microscopicity. A nonmicroscopic set forces a strict dimension drop. | 16, Theorem 3 |
| What happens at $\alpha=1$? | Four primes require a second integral. For $\psi(y)=\exp(-(\log y)^\tau)$ with $0<\tau<1$, infinite measure occurs exactly for $\tau\le1/2$. | 16, Theorem 6 |

Microscopic means admitting, for every $0<\epsilon<1$, a cover by intervals of lengths at most $\epsilon^j$, one per $j\ge1$. The four-prime theorem uses holes of proportional size in every interval. The six-prime version needs only a nonempty compact third factor. The dimension-drop conclusion alone leaves open whether a smaller nonempty set of realizations can occur.

## Review priorities

1. **Draft 15, Lemmas 2 and 3.** Check the translated residue class on each lattice line, the role of the two primitive points on the central line, and the removal of zero determinants. The separation bound is used a second time in draft 16.
2. **Draft 15, Lemma 4.** Check the squarefree multiplier count and the estimate for other denominators when the selected denominator and the competing denominator are at very different scales. The common full-measure set comes from countably many prime supports and rational tolerances.
3. **Draft 16, Sections 5.4–5.6.** The precision is chosen after all rank pairs through the next rank have been covered. The larger interval is assigned to the lower rank. Reversing either choice would require a new proof.
4. **Draft 16, Section 6.** Check the Fubini selection in the necessity proof for the second integral. One coordinate retains a positive-measure set of candidates until the next threshold has been chosen. The old coordinate moves to a scaled copy. Uniformity of the tail estimate in that scale is essential.

The citations give context for the counting problem, Hausdorff measure and microscopic sets. Establishing priority would require further comparison with the literature on these topics and on mixed approximation.

## Reproduction

Use Python 3, pdfLaTeX with the packages listed in the sources, and Poppler. Run from the extracted directory.

~~~sh
python build_papers.py --render
python check_outputs.py
python checks/finite.py
~~~

The finite checks use integer arithmetic and the Python standard library. The recorded run counts 2,196,864 finite cases, some overlapping. These include scalar inequalities, determinant counts, switch margins and endpoint cases. They give no proof of an infinite construction.

The Lean checks use Lean 4.34.1 with a prebuilt Mathlib checkout at revision d13f23b723b8a846827a245b89c10fc7d3f11612. The checker reads the existing build and verifies the revision and Lean version. Replace the path with that checkout.

~~~sh
python checks/check.py --fresh --mathlib /path/to/mathlib
~~~

| Module | Scope of fresh replay |
|---|---|
| Scales.lean | Scalar minimization, balance, two-level cost and radius estimates |
| Barriers.lean | Clipping, nonnegative gains, projection bound and interval defect |
| Plateau.lean | Constant score on an interval and the singleton identity, including both endpoints |

The three logs record individual module runs. The bundle shortens the local path of the compiled object file in each log. SHA-256 digests of the Lean sources are recorded in the logs. The full theorems, limit arguments, measure estimates and novelty claims have no formal certification. SHA256SUMS covers the supplied files before rebuilding. PDF timestamps can change on rebuild.
