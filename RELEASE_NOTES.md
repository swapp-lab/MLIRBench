# MLIRBench v1.0.1 release notes

This update packages the reviewer corrections from commit b5faa1c and retains all original scientific input bytes and supplemental resources.

- Preserve raw missing/invalid predictions and award zero hard-label credit; reject legacy normalized checkpoints that would restore false credit.
- Correct gpt-oss / torch_seed3_prog30_T5_R4: hard-label credit 1 -> 0; recomputed total 66.67 -> 33.33; preserved archived ratings.
- Gpt-oss correct predictions 1383 -> 1382 / 1768, accuracy 78.2239819% -> 78.1674208%, mean aggregate 60.378060 -> 60.359202. Other model summaries and downstream tables are unchanged.
- Distinguish OFFLINE_REPRODUCTION_READY from broader scientific and release-wide followups; do not claim the remaining experiments were completed.
- Add concise commands and report paths, source-manifest checks, matching rebuilt images, and eight regression tests (236 total).
- Version package, citation, image labels and distribution metadata consistently as 1.0.1. Preserve the complete supplemental inventory and historical evidence.

All 61 paper comparisons remain accepted under the unchanged policy: 39 exact, 22 within tolerance. All 76 downstream comparisons and 64 preservation checks remain required. The eleven intentional derived-output hash changes are explicitly documented against the retained historical baseline in release/scoring-correction.json.

See FINAL_VALIDATION_REPORT.md and evidence/v1.0.1/ for actual validation scope. The independent reviewer-fix run predates the packaging-only version bump and remains identified separately. No paid model calls or new GPU/full-corpus scientific experiments are claimed. No earlier Zenodo record, GitHub release or image tag is overwritten.
