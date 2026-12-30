# 25 · Returning trajectories and the standard dimension conjecture for diagonal flows

[Manuscript](Returning-Classes.pdf) · [LaTeX](Returning-Classes.tex) · [First example in draft 24](https://github.com/Kohze/approximation-and-transport-2026-12-29/releases/tag/v1.2.0)

This research draft studies [Conjecture 3.2 of Solan’s general-flow preprint](https://arxiv.org/pdf/2106.01707v2#page=17). The proposed classification says that the upper comparison is always an equality exactly for flows with at most two distinct weights. For other flows one can have strict inequality even when all rank gaps repeatedly close and the orbit spends a positive lower proportion of its time in a compact set.

## What to check

1. The moving direction is a singleton on the main interval. The opening and closing slopes must be ordered correctly even with repeated weights. The class also has to be closed under equivalence.
2. A strict first gap freezes the shortest line during each individual excursion. The number of lattice vectors is bounded at the beginning of the interval. Its high coordinates are estimated at the end.
3. The repair argument uses independent free entries of the expanding group. Positive roots are counted with multiplicity. Reversing the flow uses duality.
4. The example proves a strict inequality. The exact ordinary dimension of these returning classes is left open.

With Python 3.11 or later and assertions enabled, run `python returns.py --max-d 12 --height 9 --trials 19500` in this directory. The script checks centered ordered weight lists formed from integers between 0 and 9 with both endpoints present, using every interior direction. It verifies the score and comparison inequalities using fractions and tests the coordinate repair independently. The final count includes repeated directions across different weight lists.

[ReturningFlags.lean](../checks/ReturningFlags.lean) certifies selected scalar inequalities only. The expansion-dimension theorem is an external input. The geometric steps and the full classification remain subject to independent review. Prepared with OpenAI Codex.
