# MLIRBench reproducibility status

## Scope

MLIRBench v1.0.0 provides archived scientific inputs,
independent metric recomputation, deterministic
compiler/runtime checks, downstream prediction replay
and an offline reviewer workflow.

The required reviewer workflow does not depend on
paid model inference or institutional computing services.

## Historical validation evidence

Earlier audited candidates demonstrated native AMD64
and ARM64 CI execution, packaged-image round-trip
validation, offline quickstarts, preservation checks,
paper comparisons, downstream replay and ARM64
full-corpus compiler experiments.

The historical audit covered 1,768 program pairs and
a 30-case disposition review.

The prior rc6 hardening commit was:

`a1f1f04bc4a8357bbf473060ca59fed670686f3a`

Historical results do not certify subsequently
modified source or newly packaged distribution bytes.

See [FINAL_VALIDATION_REPORT.md](FINAL_VALIDATION_REPORT.md)
for historical validation evidence.

## Scientific limitations

- Historical execution-label provenance remains
  REVIEW_REQUIRED.
- Original historical runtime inputs have not been
  established.
- Archived reasoning and judge replay is not fresh
  model inference.
- Fresh CPU execution does not establish universal
  semantic equivalence.
- Semantic-label conflicts remain documented.
- Optional GPU checkpoint inference requires separate
  experimental evidence.
- Future OS package resolution is not asserted to be
  permanently frozen.
- Excluded judging-ablation experiments remain outside
  the required reproduction scope.

Engineering test success alone does not justify
reclassifying NOT_SUBMISSION_READY.

## Release-specific verification

Actual validation of the final source, container and
archive must be established through version-specific
reports and checksums.

See [docs/RELEASE_GATES.md](docs/RELEASE_GATES.md)
for the required validation, redistribution and
publication gates.

No artifact evaluation badge is asserted by this
document.


## Source and distribution integrity

The source repository and the complete offline distribution
are distinct deliverables.

The source repository retains the scientific source and
reference checksum manifests. The complete distribution
manifest, exported container image and image inventory are
generated during release packaging.

Historical repair classifications and original-file
checksums describe their respective historical snapshots,
not the final v1.0.0 source tree.

The versioned release metadata defines the canonical
release identity. Actual publication status, immutable
image digests, archive checksums and validation results
are established by release-specific evidence.

Canonical release identifiers do not establish that
the corresponding public resources are available.
