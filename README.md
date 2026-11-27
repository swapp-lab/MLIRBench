# MLIRBench: A Benchmark and Dataset for Compiler and Hardware-Aware Reasoning (v1.0.0)

MLIRBench is a benchmark and dataset for evaluating
compiler and hardware-aware reasoning in large language
models. It provides execution-validated MLIR program pairs,
archived model reasoning and judge records, reproducible
evaluation workflows, and downstream learning experiments.

This repository contains the v1.0.0 research implementation
and artifact evaluation infrastructure accompanying the
CGO 2027 paper.

- **Paper:** [arXiv:2611.14881](https://arxiv.org/abs/2611.14881)
- **Version:** 1.0.0
- **Canonical repository:** `swapp-lab/MLIRBench`
- **Benchmark:** 1,768 program pairs across Linalg and Torch
- **Reasoning dataset:** 15,912 records from nine models

The release-specific validation reports establish the
verification status of the exact distributed bytes.
See [STATUS.md](STATUS.md) for scientific limitations
and [GITHUB_DOWNLOAD.md](GITHUB_DOWNLOAD.md) for
distribution instructions.

## Start here: complete offline distribution

Prerequisites: Docker Engine 29+ with the containerd image store (Docker Desktop is supported), Python 3.10+ for host verification, Bash, and at least 20 GB free disk space. The container has Python 3.11 and all required tools; no host MLIR or Python package installation is required.

Obtain these **two files together** from the approved v1.0.0 distribution location listed in [GITHUB_DOWNLOAD.md](GITHUB_DOWNLOAD.md):

- `MLIRBench-CGO2027-AE-v1.0.0.tar.gz`
- `MLIRBench-CGO2027-AE-v1.0.0.tar.gz.sha256`

```bash
# In the directory containing both delivered files (macOS):
shasum -a 256 -c MLIRBench-CGO2027-AE-v1.0.0.tar.gz.sha256
# Linux alternative: sha256sum -c MLIRBench-CGO2027-AE-v1.0.0.tar.gz.sha256

tar -xzf MLIRBench-CGO2027-AE-v1.0.0.tar.gz
cd MLIRBench-CGO2027-AE-v1.0.0
python3 -B release_tools/verify_distribution.py
docker load -i docker/mlirbench-ae-v1.0.0-image.tar
AE_IMAGE_SOURCE=local AE_IMAGE=ghcr.io/swapp-lab/mlirbench-ae:1.0.0 ./ae.sh quickstart
```

The distribution format is a plain gzip-compressed
tar archive containing exactly one versioned top-level
directory. The accompanying SHA-256 sidecar must match
the actual downloaded archive bytes. GitHub-generated
source archives are not substitutes for the complete
offline distribution.

The experiment container runs with networking disabled. No model keys, paid inference, GPU, institutional services, GitHub access or registry pull is needed after the complete archive is acquired. Each command starts one disposable reviewer container; no Compose stack or companion database is used.

Output is written outside the artifact, under `../MLIRBench-AE-runs/quickstart-<timestamp>-<pid>/`. Open its `START_HERE.md`. To choose a different host folder, set `AE_OUTPUT_ROOT=/absolute/path/to/results`. Each run uses a new subdirectory and refuses to overwrite completed outputs. Repeat the same command for an independent second run.

## Online reproduction

The canonical v1.0.0 container reference is
`ghcr.io/swapp-lab/mlirbench-ae:1.0.0`.

Once the matching source and container are available
through the approved release channels, run:

```bash
./ae.sh quickstart
```

The launcher pulls the native architecture variant
and verifies the runtime source fingerprint. Do not
bypass a fingerprint mismatch. The source, container,
release metadata and distributed archive must refer
to the same audited v1.0.0 release.

## Scientific scope

Frozen inputs remain 1,768 program pairs (888 Linalg, 880 Torch), 15,912 saved reasoning records from nine models, and 15,907 judged records. The required quickstart verifies inputs, runs the supplied tests, replays all four archived stages, recomputes objective correctness and scores, compares paper tables, replays downstream saved-prediction metrics, checks archived compiler arithmetic and compiles/executes representative Linalg/Torch pairs.

Historical engineering validation recorded 228
passing tests. Release-specific reports establish the
test count and results for the actual distributed
version. Scientific verification includes 64
preservation checks, 61 benchmark comparisons
(40 exact and 21 within the unchanged 0.15/100 Table 4
policy), 76 downstream comparisons, and repeated
representative CPU execution checks. These expected
results do not replace actual validation evidence.

Archived replay is not new LLM inference. Fresh CPU equality covers the tested shared-input suite, not universal semantic equivalence. Historical input provenance, semantic-label conflicts, GPU training/inference and the explicitly excluded judging ablation remain documented limitations.

The corrected optional catalog excludes unused Linalg `L2_R2`; frozen records retain their original provenance. Optional mutation preflight and actual request defaults now both use `gpt-5.5`; judge defaults remain `gpt-5.4-mini`. Network-intercepted SDK tests can verify configuration, not paid provider access or availability. Gemini execution assistance is not implemented by the deterministic CPU stage. No new model observations were generated.

## Contents and verification

The complete offline distribution is designed
to include the versioned source, scientific bundles,
exported two-platform container image, supplemental
experiment assets and validation evidence.

The previously assembled candidate contained 914
verified Nova asset entries, including eleven adapter
models. The final distribution inventory records the
actual included assets, subject to redistribution
authorization. Historical rc5 and rc6 evidence remains
separate from v1.0.0 release-specific evidence.

`MANIFEST.sha256` covers every regular file except itself, including the image. `release/scientific-reference.sha256` pins protected scientific source/data; `release/scientific-files.sha256` covers distributed source implementation. `docker/image-inventory.json` records actual image identities. No `.git`, caches, AppleDouble metadata, virtual environments or credential files belong in the package.

- [ARTIFACT.md](ARTIFACT.md): stages, compiler checks and optional live experiments.
- [REPRODUCIBILITY.md](REPRODUCIBILITY.md): result-to-command mapping and scope.
- [PROVENANCE.md](PROVENANCE.md): repair decisions and preservation.
- [FINAL_VALIDATION_REPORT.md](FINAL_VALIDATION_REPORT.md): historical validation evidence.
- [STRUCTURE.md](STRUCTURE.md): package layout.
- [GITHUB_DOWNLOAD.md](GITHUB_DOWNLOAD.md), [ZENODO.md](ZENODO.md): transport/publication instructions.
- [docs/live-configuration.md](docs/live-configuration.md): optional live configuration.

## License and model checkpoints

The MLIRBench implementation is released under the [Apache License 2.0](LICENSE). The MLIRBench benchmark dataset is released under [CC BY 4.0](DATA_LICENSE.md).

The downstream experiments use eleven MLIRBench
LoRA adapters. Their separate license notice is
[Apache-2.0](ADAPTER_LICENSE.md); inclusion in a public
distribution is subject to documented redistribution
authorization. See the [model card](MODEL_CARD.md)
for the adapter inventory and intended use.

The Qwen2.5-Coder-14B-Instruct base weights and
tokenizer are not distributed with MLIRBench.
Third-party materials remain subject to their
respective terms.

Please cite the [MLIRBench paper](https://arxiv.org/abs/2611.14881) when using this work. See [CITATION.cff](CITATION.cff).
