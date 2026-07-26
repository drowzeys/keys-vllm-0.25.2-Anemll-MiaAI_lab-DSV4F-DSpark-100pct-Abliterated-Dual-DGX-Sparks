# Credits

**This publication exists because of Anemll and MiaAI-Lab.** Please give them full credit.

## ★ Primary — Anemll

**Anemll** ships the prebuilt DSpark-capable vLLM runtime for DGX Spark / GX10 that this repo pins by default.

- GitHub: https://github.com/Anemll/dspark-vllm-gx10  
- Image: `ghcr.io/anemll/dspark-vllm-gx10:0.1.1`  
- Reported engine line: vLLM **0.25.2.dev0** with native DSpark, NVFP4 DS-MLA, b12x MoE support  

Without Anemll’s image, dual-Spark DSV4F+DSpark on GB10 is a multi-day rebuild. **Pull their image. Star their repo.**

## ★ Primary — MiaAI-Lab

**MiaAI-Lab** packages the two-node DGX Spark launch path this repo vendors under `recipe-2x/`.

- GitHub: https://github.com/MiaAI-Lab/DeepSeek-v4-Flash-DSpark-2x-DGX-Spark  
- Compose TP=2, fabric env template, start/stop/smoke, 1M NVFP4 profile, worker-first orchestration  

`recipe-2x/` is their work, retained with attribution. **Star their repo.**

## Model & DSpark lineage

| Contributor | Contribution | Link |
|-------------|--------------|------|
| **DeepSeek-AI** | DeepSeek-V4-Flash / DSpark research | https://huggingface.co/deepseek-ai |
| **Fraser Price** | DSpark model/runtime publications | https://huggingface.co/fraserprice/DeepSeek-V4-Flash-DSpark · https://github.com/fraserprice/dspark-vllm |
| **Rafael Caricio** | DSpark vLLM integration PRs | https://github.com/rafaelcaricio/vllm/pull/1 |
| **TonyD2Wild** | NVFP4 KV dual-Spark recipe lineage | https://github.com/tonyd2wild/DeepSeek-v4-Flash-DSpark-1M-NVFP4-KV-2x-DGX-Spark |

## Keys (drowzeys) — this layer only

- **100% abliterated** weight edit on stock DSV4F-DSpark: SRA `wo_b` L10–42 λ=3.5, MTP stock (33 tensors)  
- Spec-Kit standardized agent package (`AGENTS.md`, `.specify/`) for one-shot dual-Spark setup  
- Published benches on Anemll+MiaAI live stack  
- Historical concurrency patch (request-stable DSpark slots) used in the broader DSpark-on-Spark line:  
  https://github.com/drowzeys/Keys-Concurrency-Patch-for-DSpark-DeepSeek-V4-Flash  

Keys does **not** claim ownership of Anemll’s runtime or MiaAI’s dual-node packaging.

## Infrastructure

- vLLM, FlashInfer, NVIDIA CUDA / NCCL / Blackwell tooling  
- Docker / Compose  

## License notes

- Repo scripts/docs: MIT unless a file states otherwise  
- `recipe-2x/` files keep MiaAI / upstream notices  
- Patches: Apache-2.0 lineage from vLLM / DSpark / Keys concurrency work  
- Weights: DeepSeek model license + `RESPONSIBLE_USE.md`  
- Anemll GHCR image: Anemll / base image terms  
