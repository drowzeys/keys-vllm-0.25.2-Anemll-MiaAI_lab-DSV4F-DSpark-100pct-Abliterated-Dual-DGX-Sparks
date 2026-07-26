# Spec 001 — Abliterated DSV4F + DSpark on Dual DGX Sparks

## Problem

Operators need a **one-shot, agent-operable** path to serve **DeepSeek-V4-Flash-DSpark**
with **~100% refusal bypass** on **two DGX Sparks**, without rebuilding vLLM from
scratch or reverse-engineering fabric flags.

## Goals

1. Pin **Anemll** prebuilt image (`dspark-vllm-gx10:0.1.1`, vLLM 0.25.2.dev0 line).
2. Vendor **MiaAI-Lab** 2× Spark recipe (`recipe-2x/`) with clear attribution.
3. Publish **100% abliterated** weights (HF gated) + meta + benches.
4. Provide **Spec-Kit** scaffolding + `AGENTS.md` so a coding agent can execute setup.
5. Enforce **GPU util ≤ 0.85** on unified-memory GB10.

## Non-goals

- Replacing Anemll or MiaAI as primary authors of runtime/packaging.
- Hosting multi-GB Docker images inside git.
- Claiming production safety for abliterated weights.

## Acceptance criteria

- [x] Public GitHub recipe with CREDITS + RESPONSIBLE_USE + AGENTS.md  
- [x] Public gated HF weights repo with same title  
- [x] Patches + MiaAI scripts present under `recipe-2x/` and `patches/`  
- [x] Bench artifacts for reablit 100% under `results/`  
- [x] One-shot script pulls Anemll image and prepares env  

## Dependencies

- 2× NVIDIA DGX Spark (GB10), RoCEv2 fabric  
- Docker + Compose, SSH between nodes  
- Hugging Face access to gated weights  
