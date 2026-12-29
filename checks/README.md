# Evidence for the final collection

[Research guide](../00-Guide/Research-Guide.pdf) · [Draft index](../README.md)

## Lean and its scope

The [digest check](lean-sources.log) compares 33 source files with 20 transcripts. These comprise 19 new files in the collection and 14 files in the two original projects. The original source projects remain outside this archive. The public copies omit machine-specific prefixes from compiler output paths. Source hashes and proof results are unchanged. The transcripts record Lean 4.34.1 on Mathlib revision d13f23b723b8a846827a245b89c10fc7d3f11612. A digest check verifies recorded bytes and outcomes. Only a separate kernel replay rechecks the proofs.

| Source | Scope of the recorded proof |
|---|---|
| [Original strict inequality](original-bhv-replay.log) | Full dimension for strict separation at a single prime, with the original definitions. |
| [Original uniform spectrum](original-uniform-replay.log) | The two components LocalCut and Reinsert. The general spectrum argument remains a manuscript proof. |
| [01](../01-Mixed/VERIFICATION.md) | All-prime upper bound on the unit interval, determinant and conditional exclusion estimates, conditional mass theorem, finite programs and gauge properties. The complete lower construction and packing conclusion remain outside the certificate. |
| [02](../02-Fourier/REVIEW.md) | Algebraic elimination of a cutoff parameter and the region where the resulting bound is sharp. |
| [03](../03-Uniform/REVIEW.md) | Growth inequality for runs, three-cut elimination and an example. |
| [05](../05-Dilations/REVIEW.md) | Scalar obstruction to the six-dimensional endpoint and the finite deletion estimate. |
| [09](../09-Counts/REVIEW.md) | Return and envelope lemmas. The arithmetic realization of every profile remains in prose. |
| [10](../10-Limits/REVIEW.md) | Recovery of a primitive residue label using determinant-one partners. |
| [11](../11-Graph/REVIEW.md) | Finite inequalities for discretizing the levels. |
| [12](../12-Dimension/REVIEW.md) | Overlap, stability, subdivision and error bounds. |
| [14](../14-Accuracy/REVIEW.md) | Local clipping, increments and inversion for finite lists. |

Drafts 04, 06, 07, 08 and 13 are written mathematics with computational checks. No full new manuscript has been verified end to end in Lean.

Run from the collection root. The optional workspace argument is the directory containing bhv_direct and uniform_spectrum_release.

    python verify_evidence.py
    python verify_evidence.py --workspace ../../..

For fresh replays, follow [the original build instructions for the new modules](../01-Mixed/VERIFICATION.md), then run the source-specific commands from the notes. When using an extracted archive, supply the location of the separate prebuilt Mathlib checkout via --mathlib. Running the following helper without an argument prints the exact command list. It does not install dependencies.

    python checks/replay_all.py
    python checks/replay_all.py --mathlib PATH_TO_PREBUILT_MATHLIB --run

## Finite comparisons and output checks

The [batch log](finite-rerun.log) and [input manifest](finite-rerun.json) record 28 successful commands, with the Python, NumPy and SciPy versions, durations, source file hashes and exit codes. The [accuracy check](../14-Accuracy/check_accuracy.log) and [tetralattice check](../07-Orbits/check_tetralattice.log) were run separately. The [individual outputs](finite/01.log) follow the batch order. Some tests use floating-point comparisons. The numerical results are finite controls, with no inference of convergence or of the truth of a complete theorem.

    python run_checks.py --workers 3
    python 14-Accuracy/check_accuracy.py
    python 07-Orbits/check_tetralattice.py
    python build_papers.py --render
    python check_outputs.py

The [PDF check](pdf-checks.log) verifies the page counts, text extraction, reference labels and bibliography keys. It does not evaluate logical claims. The package utility checks Markdown paths and every archived file against CONTENTS.sha256, a manifest of the archive contents. The companion checksum covers the whole ZIP.

The [combined reader build](reader.log) assembles the papers in review order with a contents page and return links. It resolves the named internal references of each original separately before combining pages, to avoid collisions between identically named sections and theorems. After saving, the script reopens the reader to check internal destinations and external URI annotations. This is a structural test of links, with no assertion that remote sites remain available.

    python build_reader.py

## Archive read-back

After producing packages/Review.zip from the collection root, run the following command. It compares all archived bytes with the collection and the manifest, verifies the batch input digests and recorded output lengths, and runs a selection of checks in a fresh temporary extraction. It requires the same Python packages and Poppler used by the output checks. It does not launch Lean.

    python checks/check_archive.py
