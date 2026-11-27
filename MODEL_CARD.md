# MLIRBench Downstream LoRA Adapters

MLIRBench includes eleven parameter-efficient fine-tuned (LoRA) adapters used in its downstream compiler-reasoning experiments. These are **adapter checkpoints**, not standalone language models.

## Base model

- **Model:** [`Qwen/Qwen2.5-Coder-14B-Instruct`](https://huggingface.co/Qwen/Qwen2.5-Coder-14B-Instruct)
- **Architecture:** Causal language model with LoRA adapters
- **Base-model weights:** Not included in this release
- **Adapter weights:** Included in the complete artifact under `assets/nova/`

## Released adapters

| Downstream experiment | Checkpoints | LoRA rank | LoRA alpha | Location |
| --- | ---: | ---: | ---: | --- |
| DT1: Linalg optimization-benefit classification | 5 cross-validation folds | 16 | 32 | `assets/nova/DT1_ELEMENTWISE/outputs/final_cv/sft/fold_*/adapter/` |
| DT1: Torch optimization-benefit classification | 5 cross-validation folds | 16 | 32 | `assets/nova/DT1_TORCH_OPT/outputs/final_cv/sft_unbalanced/fold_*/adapter/` |
| DT2: Semantic transformation | 1 | 64 | 128 | `assets/nova/outputs/dt2_all-dataset/adapter/` |

Each listed adapter directory contains a `adapter_config.json` and an `adapter_model.safetensors` file. The precise distributed checkpoint bytes are governed by the complete artifact's checksums and manifests.

## Intended use and reproduction scope

These adapters support research into compiler-aware code reasoning and the downstream tasks described in the MLIRBench paper. Use them with a compatible copy of the separately obtained Qwen base model and the accompanying experiment configurations.

The default offline MLIRBench evaluator **recomputes metrics from saved downstream predictions**. It does not reload these adapters, repeat GPU training, or regenerate checkpoint predictions. Fresh checkpoint inference requires a compatible GPU environment and independently obtained base-model weights; it is not claimed as reproduced by the CPU quickstart.

## License

The eleven MLIRBench adapter weight files are distributed under **Apache-2.0**; see [`ADAPTER_LICENSE.md`](ADAPTER_LICENSE.md) and [`LICENSE`](LICENSE). The benchmark dataset is **CC BY 4.0**; see [`DATA_LICENSE.md`](DATA_LICENSE.md). The upstream Qwen model and other third-party components retain their own terms.

## Citation

```bibtex
@misc{maganti2026mlirbench,
  title         = {MLIRBench: A Benchmark and Dataset for Compiler and Hardware-Aware Reasoning},
  author        = {Maganti, Pranava Sai and Peddireddy, Meghasyam and Hossain, Muzakker and Gao, Kaining and Ahmed, Farhan and Jannesari, Ali},
  year          = {2026},
  eprint        = {2611.14881},
  archivePrefix = {arXiv},
  primaryClass  = {cs.PL}
}
```
