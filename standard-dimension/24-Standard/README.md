# 24 · Standard dimension of trajectory sets and a conjecture of Solan

Read [the six-page manuscript](Standard-Dimension.pdf) or its [LaTeX source](Standard-Dimension.tex). Section 1 gives the proposed counterexample to [Conjecture 3.2, page 17](https://arxiv.org/pdf/2106.01707v2#page=17). The expansion-dimension theorem and the comparison upper bound are consistent with this example.

For weights (−2, −1, 3) the prescribed row of logarithmic minima is (−2t, t, t) up to bounded error. At large times the first vertex is strict. The required vector comes from a finite set and one such vector recurs. It places the shear on a line indexed by a lattice vector. This gives a countable union of lines, while the conjectured formula gives 7/4. The upper bound one suffices to contradict the formula. Section 2 proves the lower bound and a product formula, and Section 3 gives an unbounded discrepancy as the rank increases.

## Review and reproduction

* Check the definition of the equivalence class, the direction score in Definition 2.30, and the ordering of the positive differences in Section 4.3 of the cited preprint. The counterexample uses a permanent rational flag.
* From this directory use `python roots.py --trials 18500 --max-d 18` with assertions enabled to reproduce the finite checks. The score is evaluated from the nested sets of weights.
* [ShortestLine.lean](../checks/ShortestLine.lean) checks a finite-witness lemma, its application to the coordinate equations and the arithmetic comparison. It assumes the finite collection and small errors. The source contains the exact hypotheses.

Prepared with OpenAI Codex. The results are proposed for independent proof and priority review. The computations and formal lemmas do not certify the full argument.
