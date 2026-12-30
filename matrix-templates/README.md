# Matrix templates and successive minima

**Seven research drafts · 30 December 2026 · 79 pages**

These manuscripts propose results for independent review. Prepared with OpenAI Codex. The written proofs, priority and significance remain open to scrutiny. No full theorem about Hausdorff or packing dimension is certified by the checks here.

| Draft and PDF | Proposed contribution | What to check first |
|---|---|---|
| [17 · Individual template classes](17-Matrices/Template-Classes.pdf) | A resolution formula in every rectangular shape, including varying tolerances. | The endpoint joins and the loss estimate for the local replacement. |
| [18 · Joint frequencies](18-Windows/Joint-Windows.pdf) | A joint lower and upper frequency problem reduced to linear programs. | The common potential and which equality faces must be met. |
| [19 · Accuracy profiles](19-Profiles/Accuracy-Profiles.pdf) | Simultaneous inverse tests from limiting trajectories. | The transition from interval restrictions to a family of approximants. Depends on 17. |
| [20 · Fixed constants](20-Constants/Fixed-Constants.pdf) | A formula under a restriction on mixed groups, including the planar case. | Nearby times force longer intervals of separation. |
| [21 · Variation cost](21-Variation/Variation-Cost.pdf) | A minimum cost for prescribed curves in the setting of draft 20. | The interval comparison and the continuous limit. |
| [22 · Cumulative contraction](22-Rounding/Cumulative-Contraction.pdf) | Rounding with bounded error at every time, including occupation estimates in rank one. | The moving groups that cross and the order of quantifiers in the finite tests. |
| [23 · Separated observations](23-Heights/Height-Constraints.pdf) | An observation formula and trade-offs between Hausdorff and packing excesses for one linear form. | Clipping outside a prescribed interval and the inverse tests in Section 5. |

Each folder includes LaTeX, a README and reproducible finite experiments. To build all seven papers from this directory use `python build_papers.py` with pdfLaTeX. For the pagination and text checks use `python check_outputs.py` with Poppler. See [Lean evidence](checks/README.md) for proof boundaries and commands. The source of a check specifies all hypotheses. Finite tests cannot establish claims at infinite time.
