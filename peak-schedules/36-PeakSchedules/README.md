# 36 · A variational principle for critical counts on prime-divisible grids

[Manuscript](Peak-Schedules.pdf) · [LaTeX](Peak-Schedules.tex)

A proposed dimension formula above an explicit threshold for simultaneous prescriptions of empty subsequences and failures of full counts. Includes a maximal dimension criterion for constant peaks and a four-prime dimension spectrum. The sufficient covering base in draft 35 decreases from 64 to 64/5. Positive requirements are on the compact peak set. Exclusions can run through the whole critical domain. The conclusion about entire exact sets uses the extension property in equation (3).

## Review priorities

1. Check extraction of the real schedule in Section 3, especially the inequality outside the original prime list, and the dimensions at which the estimate for a pair of fractions ensures separation. When heights vary widely, the numerical threshold may give no information beyond the direct construction.
2. Sections 5 and 6 sum first over possible right sides in the intermediate range of denominators. In the last range check the units after dividing out the gcd before applying [Shparlinski's rectangle bound](https://arxiv.org/abs/1103.2879).
3. Section 7 uses the gap assumption to move between excluded markers. Check the two radii used in one sequence of slots and the restriction on the history ending at each late level. Background and notation are in [drafts 15 and 16](https://github.com/Kohze/approximation-and-transport-2026-12-29/releases/tag/v1.1.0) and [draft 35](https://github.com/Kohze/approximation-and-transport-2026-12-29/releases/tag/v1.13.0).

Run `python schedules.py` with assertions enabled to reproduce [schedules.json](schedules.json). The script compares a direct count to the full discrete Fourier expansion on finite examples. [PeakSchedules.lean](../checks/PeakSchedules.lean) checks selected scalar identities and inequalities.

Prepared with OpenAI Codex. The proofs, dependencies and priority need independent review.
