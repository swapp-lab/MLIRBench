# MLIRBench Model Adapter License

The eleven MLIRBench LoRA adapter checkpoints identified below are made available under the **Apache License, Version 2.0 (Apache-2.0)**. The full license text is provided in the repository's [`LICENSE`](LICENSE) file.

## Covered checkpoints

This notice applies to the `adapter_model.safetensors` files in these directories within the complete MLIRBench artifact distribution:

- `assets/nova/DT1_ELEMENTWISE/outputs/final_cv/sft/fold_0/adapter/` through `fold_4/adapter/` (five Linalg adapters).
- `assets/nova/DT1_TORCH_OPT/outputs/final_cv/sft_unbalanced/fold_0/adapter/` through `fold_4/adapter/` (five Torch adapters).
- `assets/nova/outputs/dt2_all-dataset/adapter/` (one semantic-transformation adapter).

These checkpoints contain parameter-efficient adaptation weights for [`Qwen/Qwen2.5-Coder-14B-Instruct`](https://huggingface.co/Qwen/Qwen2.5-Coder-14B-Instruct). **The Qwen base-model weights and tokenizer are not included.** The Qwen model is provided separately by its publisher under its own Apache-2.0 license and terms. This notice does not relicense the base model or any other third-party content.

Some original adapter README files contain a generic, unset license field. Those files are preserved as archived checkpoint metadata; for the eleven **MLIRBench adapter weight files expressly listed above**, this distribution-level notice is the applicable license statement.

The MLIRBench software implementation is separately licensed under Apache-2.0; the MLIRBench benchmark dataset is licensed under **Creative Commons Attribution 4.0 International (CC BY 4.0)** as described in [`DATA_LICENSE.md`](DATA_LICENSE.md). Third-party software and assets retain their respective licenses.

## Citation

If you use these adapters in research, please cite:

Pranava Sai Maganti, Meghasyam Peddireddy, Muzakker Hossain, Kaining Gao, Farhan Ahmed, and Ali Jannesari. *MLIRBench: A Benchmark and Dataset for Compiler and Hardware-Aware Reasoning*. arXiv:2611.14881, 2026. https://arxiv.org/abs/2611.14881
