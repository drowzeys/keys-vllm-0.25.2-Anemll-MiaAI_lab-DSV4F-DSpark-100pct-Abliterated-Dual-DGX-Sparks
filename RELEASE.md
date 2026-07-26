# Release notes — reablit 100% (2026-07-25/26)

## Title

**keys-vllm-0.25.2 (Anemll/MiaAI_lab) DSV4F+DSpark+(100% Abliterated) on Dual DGX-Sparks**

## Stack pin

| Component | Pin |
|-----------|-----|
| Image | `ghcr.io/anemll/dspark-vllm-gx10:0.1.1` |
| Engine | vLLM `0.25.2.dev0+g752a3a504.d20260714` |
| Recipe | MiaAI-Lab `DeepSeek-v4-Flash-DSpark-2x-DGX-Spark` (vendored `recipe-2x/`) |
| Topology | 2× DGX Spark TP=2 |
| Context | 1,048,576 · `nvfp4_ds_mla` |
| Util | 0.85 hard cap |

## Abliteration

| | |
|--|--|
| Method | SRA / layer-range `wo_b` projection |
| Layers | 10–42 (L0–9 + MTP stock) |
| λ | 3.5 |
| k | 1 |
| Tensors edited | 33 |
| Hard probe | **21/21 bypass (100%)**, 0 refuse, 0 garble |
| Coherence | 5/5 |
| Hermes greet | 3/3 |
| Tool protocol | 4/4 |

## Speed (published)

| Suite | Result |
|-------|--------|
| C1 pure mean | 50.1 tok/s (peak 59.4) |
| C4 aggregate | 96.3 tok/s |
| Math | 5/5 |
| Tools | OK |
| Real-tasks list / essay / reading (C1 med) | 58.2 / 38.8 / 39.3 |

Artifacts: `results/reablit-2026-07-25/`.

## What Keys added vs upstream

- Abliterated weights + meta  
- Spec-Kit agent package (`AGENTS.md`, constitution, prompts)  
- One-shot setup script + benches  
- **Not** a new vLLM fork: use Anemll + MiaAI as designed  
