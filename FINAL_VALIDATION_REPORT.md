# MLIRBench v1.0.1 validation evidence

The exact final package is checked by release_tools/verify_distribution.py, its complete MANIFEST.sha256, scientific/source manifests, frozen inputs, documented scoring correction, 914-entry supplemental inventory, OCI blob checks and source/version identity checks.

Actual new-version runtime outcomes, source fingerprints and image configurations are recorded under evidence/v1.0.1/. The external reviewer-fix result is included under evidence/reviewer-fix-baseline/ with its original source fingerprint, before the v1.0.1 packaging-only version bump. Historical evidence/label-review/ and evidence/native-ci/ retains original identities.

The required workflow expects 236 tests with no failures/errors/skips, 61 accepted paper comparisons (39 exact and 22 within the existing Table 4 tolerance), 76 downstream comparisons, 13 split checks, 64 preservation checks and fresh Linalg/Torch demonstrations. Numerical policies and frozen scientific input bytes are unchanged.

ARM64 native and AMD64 emulated evidence must be reported separately. An emulated AMD64 pass does not establish native AMD64 behavior or performance. GPU training/inference, full-corpus compiler/backend experiments and historical semantic-label validity are not independently re-established by this package. Publication/download verification is separate from local package verification; no new public DOI or registry publication is claimed before it occurs.
