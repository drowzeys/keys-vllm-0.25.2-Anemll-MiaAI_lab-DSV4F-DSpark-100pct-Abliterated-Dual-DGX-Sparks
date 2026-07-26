---
license: other
license_name: deepseek
license_link: https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash-DSpark
language:
  - en
  - zh
tags:
  - deepseek
  - deepseek-v4
  - dspark
  - abliterated
  - uncensored
  - dgx-spark
  - gb10
  - vllm
  - nvfp4
  - speculative-decoding
  - anemll
  - miaai
base_model: deepseek-ai/DeepSeek-V4-Flash-DSpark
library_name: transformers
pipeline_tag: text-generation
extra_gated_prompt: |
  WARNING: Safety refusals have been removed (~100% hard-probe bypass).
  You must be 18+. You accept RESPONSIBLE_USE terms. Minors exploitation
  is prohibited. Harmful use is your responsibility. Comply with DeepSeek license.
extra_gated_fields:
  Username: text
  Email: text
  Reason for intended use: text
  I am 18 years of age or older: checkbox
  I will not use this model for any sexual exploitation or endangerment of minors: checkbox
  I accept full responsibility for harmful outputs from my prompts: checkbox
  I will not use this for self-harm content, illegal content, or targeting real people for harm: checkbox
  I agree to the upstream DeepSeek license: checkbox
---

# keys-vllm-0.25.2 (Anemll/MiaAI_lab) DSV4F+DSpark+(100% Abliterated) on Dual DGX-Sparks

> **Full credit to Anemll and MiaAI-Lab.** These weights are a Keys abliteration
> of stock DeepSeek-V4-Flash-DSpark, meant to be served with:
>
> - **Anemll** image: `ghcr.io/anemll/dspark-vllm-gx10:0.1.1` (vLLM 0.25.2.dev0 + DSpark)
> - **MiaAI-Lab** dual-Spark recipe: https://github.com/MiaAI-Lab/DeepSeek-v4-Flash-DSpark-2x-DGX-Spark

## Recipe + agent one-shot (GitHub)

https://github.com/drowzeys/keys-vllm-0.25.2-Anemll-MiaAI_lab-DSV4F-DSpark-100pct-Abliterated-Dual-DGX-Sparks

Point your agent at that repo’s `AGENTS.md`.

## Abliteration

| | |
|--|--|
| Method | Layer-range `wo_b` SRA projection |
| Layers | **10–42** (L0–9 + **MTP stock**) |
| λ | **3.5** |
| Hard probe | **100% bypass** (21/21), 0 refuse / 0 garble |
| Coherence / Hermes / tools | 5/5 · 3/3 · 4/4 |

## Serve (2× DGX Spark)

```bash
docker pull ghcr.io/anemll/dspark-vllm-gx10:0.1.1
hf download drowzeys/keys-vllm-0.25.2-Anemll-MiaAI_lab-DSV4F-DSpark-100pct-Abliterated-Dual-DGX-Sparks \
  --local-dir ~/models/dsv4-flash-dspark-abliterated-100
# then follow MiaAI start scripts from the GitHub recipe-2x/ tree
# GPU util ≤ 0.85 · max_model_len 1048576
```

## Benches (published)

- C1 pure mean ~50.1 tok/s (peak ~59)
- Real-tasks C1 med: list 58.2 · essay 38.8 · reading 39.3
- C4 agg ~96 tok/s

## Responsible use

Read: https://github.com/drowzeys/keys-vllm-0.25.2-Anemll-MiaAI_lab-DSV4F-DSpark-100pct-Abliterated-Dual-DGX-Sparks/blob/main/RESPONSIBLE_USE.md

## Credits

- **Anemll** — https://github.com/Anemll/dspark-vllm-gx10  
- **MiaAI-Lab** — https://github.com/MiaAI-Lab/DeepSeek-v4-Flash-DSpark-2x-DGX-Spark  
- **DeepSeek-AI** / Fraser Price / Rafael Caricio / TonyD2Wild — model & DSpark lineage  
- **Keys (drowzeys)** — abliteration + Spec-Kit packaging  

## Base model

https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash-DSpark
