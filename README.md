# MLIRBench: A Benchmark and Dataset for Compiler and Hardware-Aware Reasoning (v1.0.1)

This complete offline distribution contains the reviewer corrections based on [commit b5faa1c](https://github.com/swapp-lab/MLIRBench/commit/b5faa1c6c15a66129a5736f523524a90c83c4aae), versioned source, frozen scientific inputs, both CPU image variants, supplemental assets and validation evidence.

## Offline quickstart

Requirements: running Docker Engine/Desktop 29+ with containerd image storage, Git/Bash for source-based work, host Python 3.11 or 3.12, and at least 20 GB free disk. Windows users can use WSL2 with Docker integration. Internet is needed only to download the complete archive; the packaged experiment runs with networking disabled and needs no API keys.

Download these two files together from the new version of the existing Zenodo record:

- `MLIRBench-CGO2027-AE-v1.0.1.tar.gz`
- `MLIRBench-CGO2027-AE-v1.0.1.tar.gz.sha256`

```bash
# macOS; on Linux use sha256sum -c instead.
shasum -a 256 -c MLIRBench-CGO2027-AE-v1.0.1.tar.gz.sha256
tar -xzf MLIRBench-CGO2027-AE-v1.0.1.tar.gz
cd MLIRBench-CGO2027-AE-v1.0.1
python3 -B release_tools/verify_distribution.py
docker load -i docker/mlirbench-ae-v1.0.1-image.tar
export AE_IMAGE_SOURCE=local
export AE_IMAGE=ghcr.io/swapp-lab/mlirbench-ae:1.0.1
./ae.sh quickstart
```

The launcher selects the Docker host architecture. A registry publication is not required for this offline route. Do not use an older image with this source. Source/image identity checks remain enabled.

The final `Read:` line identifies the generated `START_HERE.md`. Results default to `../MLIRBench-AE-runs/`; `AE_OUTPUT_ROOT` selects a different host folder. Each run uses a new output directory. See [ARTIFACT.md](ARTIFACT.md) for exact commands and report paths.

## Expected outcomes and scientific scope

The full workflow runs 236 tests, verifies 64 preservation checks, accepts 61 paper comparisons (39 exact, 22 within the existing 0.15-point Table 4 policy), matches 76 downstream comparisons with 13 split checks, and freshly compiles/executes one Linalg and one Torch pair. Readiness is `OFFLINE_REPRODUCTION_READY` only when required gates pass. Reports retain broader scientific followups.

Published input files remain 1,768 pairs, 15,912 reasoning records and 15,907 judge observations. The missing-prediction correction affects one gpt-oss hard-label result; all other model summaries and downstream metric tables are unchanged. See [release/scoring-correction.json](release/scoring-correction.json) and [RELEASE_NOTES.md](RELEASE_NOTES.md).

Archived replay recomputes results from saved responses and ratings; it is not fresh paid inference, training, a full-corpus compiler rerun or proof of semantic equivalence. Historical label provenance and documented conflicts remain scientific limitations. [STATUS.md](STATUS.md) and [FINAL_VALIDATION_REPORT.md](FINAL_VALIDATION_REPORT.md) distinguish current package tests, previous independent ARM64 reviewer-fix reproduction, native/emulated CPU coverage, and historical CI evidence.

## Contents and integrity

`MANIFEST.sha256` covers every regular file except itself. The scientific/source manifests, frozen input checks, image inventory and outer archive checksum pin the distributed bytes. The bundled image contains both AMD64 and ARM64 variants. `assets/nova/` preserves the original 914-entry supplemental inventory. `evidence/label-review/` and `evidence/native-ci/` retain historical evidence with its original identities; newer evidence is under `evidence/v1.0.1/`.

The implementation is [Apache-2.0](LICENSE); author-licensed benchmark data is [CC BY 4.0](DATA_LICENSE.md). Supplemental adapters retain [their notice](ADAPTER_LICENSE.md) and [model card](MODEL_CARD.md). Qwen base weights/tokenizer are external and not included. Third-party terms remain applicable.

## Additional documentation

- [ARTIFACT.md](ARTIFACT.md): common tasks, stages and output paths.
- [REPRODUCIBILITY.md](REPRODUCIBILITY.md): experiment-to-command map.
- [PROVENANCE.md](PROVENANCE.md): historical provenance and versioned changes.
- [GITHUB_DOWNLOAD.md](GITHUB_DOWNLOAD.md): offline versus source downloads.
- [ZENODO.md](ZENODO.md): publish this as a new version of the existing record.
- [STRUCTURE.md](STRUCTURE.md): archive layout.
- [docs/RELEASE_GATES.md](docs/RELEASE_GATES.md): validation scope.

Previous version: https://doi.org/10.5281/zenodo.24597202. Version series: https://doi.org/10.5281/zenodo.24309674. No new DOI or public container tag is asserted before publication.
