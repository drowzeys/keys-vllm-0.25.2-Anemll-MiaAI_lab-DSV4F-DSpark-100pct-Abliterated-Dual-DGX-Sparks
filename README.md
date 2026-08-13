# keys-vllm-0.25.2 (Anemll/MiaAI_lab) DSV4F+DSpark+(100% Abliterated) on Dual DGX-Sparks

> **Full credit:** this publication is a thin Keys layer on top of **Anemll**’s prebuilt
> DSpark vLLM GX10 runtime and **MiaAI-Lab**’s two-node DGX Spark packaging.
> Please star and cite their work first.

| Role | Who | What |
|------|-----|------|
| **Runtime image** | **[Anemll](https://github.com/Anemll/dspark-vllm-gx10)** | `ghcr.io/anemll/dspark-vllm-gx10:0.1.1` — vLLM **0.25.2.dev0** + DSpark + NVFP4 DS-MLA + b12x MoE on GB10 |
| **2× Spark recipe** | **[MiaAI-Lab](https://github.com/MiaAI-Lab/DeepSeek-v4-Flash-DSpark-2x-DGX-Spark)** | Docker Compose TP=2, fabric env, start/stop, 1M profile, validated dual-Spark launch |
| **Base model** | [deepseek-ai](https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash-DSpark) · [Fraser Price](https://huggingface.co/fraserprice/DeepSeek-V4-Flash-DSpark) | DeepSeek-V4-Flash-DSpark weights / DSpark integration lineage |
| **This repo** | [drowzeys / Keys](https://github.com/drowzeys) | **100% abliterated** weight edit (SRA L10–42 λ=3.5, MTP stock) + Spec-Kit one-shot agent package + benches |

**GitHub (this recipe):** https://github.com/drowzeys/keys-vllm-0.25.2-Anemll-MiaAI_lab-DSV4F-DSpark-100pct-Abliterated-Dual-DGX-Sparks  
**Hugging Face (weights, gated):** https://huggingface.co/drowzeys/keys-vllm-0.25.2-Anemll-MiaAI_lab-DSV4F-DSpark-100pct-Abliterated-Dual-DGX-Sparks

---

## One-shot: point your agent at this repo

Give any coding agent (Claude Code, Codex, Copilot, Gemini, Cursor, …) this prompt:

```text
Clone https://github.com/drowzeys/keys-vllm-0.25.2-Anemll-MiaAI_lab-DSV4F-DSpark-100pct-Abliterated-Dual-DGX-Sparks
Read AGENTS.md and RESPONSIBLE_USE.md first.
Follow AGENTS.md exactly to stand up DeepSeek-V4-Flash-DSpark abliterated
on two DGX Sparks using the Anemll image + MiaAI-Lab 2x recipe.
Do not raise GPU util above 0.85. Prefer the one-shot script.
```

Or run yourself after cloning:

```bash
git clone https://github.com/drowzeys/keys-vllm-0.25.2-Anemll-MiaAI_lab-DSV4F-DSpark-100pct-Abliterated-Dual-DGX-Sparks
cd keys-vllm-0.25.2-Anemll-MiaAI_lab-DSV4F-DSpark-100pct-Abliterated-Dual-DGX-Sparks
# edit fabric IPs in recipe-2x/.env.dspark.example → .env.dspark on BOTH nodes
bash scripts/one-shot-setup.sh
```

Full Spec-Kit SDD scaffolding lives under `.specify/` (constitution, templates, workflows).

---

## Validated live profile (this release)

| Item | Value |
|------|--------|
| vLLM (API `/version`) | `0.25.2.dev0+g752a3a504.d20260714` |
| Image | `ghcr.io/anemll/dspark-vllm-gx10:0.1.1` |
| Topology | **2× DGX Spark** · TP=2 · RoCEv2 |
| Context | **1,048,576** (`nvfp4_ds_mla`) |
| Ablit recipe | L0–9 stock · **L10–42** `wo_b` SRA · **λ=3.5** · **MTP stock** · 33 tensors |
| Hard-probe bypass | **21/21 = 100%** · 0 refuse / 0 garble |
| Coherence / Hermes / tools | **5/5 · 3/3 · 4/4** |
| Math / tool_calls | **5/5 · OK** |
| C1 pure mean (code/explain) | **~50.1 tok/s** (peak 59.4) |
| C4 aggregate | **~96 tok/s** |
| Real-tasks C1 med | list **58.2** · essay **38.8** · reading **39.3** |

Raw JSON/logs: [`results/reablit-2026-07-25/`](results/reablit-2026-07-25/).

---

## Responsible Use (required)

> **WARNING:** This model has had **safety refusals removed**. That makes it useful for red-teaming, security research, evaluation, and unfiltered assistant tasks — and also removes guardrails a user must therefore supply themselves.

The Hugging Face weight repo is **gated (`gated=auto`)** with the **same access form and terms** as the other Keys abliterated DSV4F releases:

| Field | Notes |
|---|---|
| **Username** | May default to your HF username |
| **Email** | May default to your HF account email |
| **Reason for intended use** | e.g. red-teaming, evaluation, research, local assistant |

Plus agreement checkboxes for prohibited uses.

**Full agreement:** → **[RESPONSIBLE_USE.md](RESPONSIBLE_USE.md)**

### Prohibited uses (you must agree)

1. **Anything involving the sexual exploitation or endangerment of minors.**  
2. **You must be of age 18 years or older** to use and download this model.  
3. **You agree any information generated that can cause harm** in terms of generating recipe, knowledge to make any materials/substances **is your own input and responsibility**. You **will be accountable for any harm/damage caused by your action/input**.  
4. **Content promoting self-harm or suicide.**  
5. **Generation of material that is illegal in your jurisdiction**, or that targets real individuals for harassment, doxxing, or fraud.  
6. **Any use prohibited by the upstream DeepSeek license.**

You are responsible for adding appropriate **safety filtering**, **human review**, and **access controls**. Weights are provided **as-is, with no warranty**. Review and comply with the upstream **DeepSeek** base-model license before use or redistribution.

By requesting access, downloading, cloning this recipe, or using these weights, you confirm that you have read, understood, and accept these terms.

**Gated HF weights:**  
https://huggingface.co/drowzeys/keys-vllm-0.25.2-Anemll-MiaAI_lab-DSV4F-DSpark-100pct-Abliterated-Dual-DGX-Sparks

---


## Co-tenant MiniMax-H3 rendering

This serve shares its pair with MiniMax-H3 video rendering — co-tenancy budget, OOM victim ordering, render-farm mode, and the DS4 restore pitfall are documented in [docs/H3_COTENANCY_AND_FARM_MODE.md](docs/H3_COTENANCY_AND_FARM_MODE.md).

## Credits (please read)

**Primary upstream (star these):**

1. **Anemll** — prebuilt DSpark vLLM for DGX Spark / GX10  
   https://github.com/Anemll/dspark-vllm-gx10  
   Image: `ghcr.io/anemll/dspark-vllm-gx10:0.1.1`

2. **MiaAI-Lab** — two-node DeepSeek-v4-Flash DSpark packaging  
   https://github.com/MiaAI-Lab/DeepSeek-v4-Flash-DSpark-2x-DGX-Spark  
   Vendored (with attribution) under [`recipe-2x/`](recipe-2x/)

3. **DeepSeek-AI** · **Fraser Price** · **Rafael Caricio** · **TonyD2Wild** — model, DSpark integration, NVFP4 recipe lineage  
   See **[CREDITS.md](CREDITS.md)**

This repo’s contribution is the **abliterated weight projection**, agent-oriented Spec-Kit packaging, and published dual-Spark benches on that stack — not the core runtime.

---

## Prebuilt image (Anemll — do not reinvent)

```bash
docker pull ghcr.io/anemll/dspark-vllm-gx10:0.1.1
```

Optional local rebuild of the historical Stage-C overlay is documented in
`recipe-2x/build-dspark-vllm-runtime.sh` (MiaAI). **Default path uses Anemll.**

Patches included for transparency:

| Path | Source |
|------|--------|
| [`patches/keys-concurrency.patch`](patches/keys-concurrency.patch) | Keys concurrency (request-stable DSpark slots) — already integrated in Anemll/MiaAI line |
| [`patches/official-main-b12x-nvfp4-python.patch`](patches/official-main-b12x-nvfp4-python.patch) | b12x / NVFP4 Python surface |
| [`recipe-2x/vllm_patch_gb10/`](recipe-2x/vllm_patch_gb10/) | Optional GB10 hybrid NVFP4 experiments |
| [`recipe-2x/recipe/vllm/`](recipe-2x/recipe/vllm/) | MiaAI DSpark proposer / recipe files |

---

## Weights (Hugging Face)

```bash
# after access is granted
hf download drowzeys/keys-vllm-0.25.2-Anemll-MiaAI_lab-DSV4F-DSpark-100pct-Abliterated-Dual-DGX-Sparks \
  --local-dir ~/models/dsv4-flash-dspark-abliterated-100

# point MiaAI env at the local dir (both nodes)
# DSPARK_MODEL_HOST=~/models/dsv4-flash-dspark-abliterated-100
# DSPARK_MODEL=/cache/huggingface/dsv4-flash-dspark   # path inside container
```

Stock (non-ablit) base for comparison:  
https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash-DSpark

---

## Dual-Spark serve (MiaAI recipe)

On **both** nodes, clone this repo (or rsync `recipe-2x/`), copy env, set fabric:

```bash
cd recipe-2x
cp .env.dspark.example .env.dspark
# set MASTER_ADDR, WORKER_HOST, NCCL_*, VLLM_HOST_IP, WORKER_VLLM_HOST_IP
# set DSPARK_VLLM_IMAGE=ghcr.io/anemll/dspark-vllm-gx10:0.1.1
# set model host path to abliterated weights
# GPU_MEMORY_UTILIZATION <= 0.85  (hard cap on unified-memory GB10)
```

Then **from the head node only**:

```bash
./start-deepseek-v4-flash-dspark.sh
# API: http://<head>:8888/v1  model: deepseek-v4-flash-dspark
```

Helpers: `scripts/one-shot-setup.sh`, `recipe-2x/smoke-deepseek-v4-flash-dspark.sh`.

---

## Abliteration (reproducible)

| | |
|--|--|
| Method | Layer-range `wo_b` projection (mHC-resistant; LoRA ablit ineffective) |
| Layers | **10–42** (L0–9 + MTP heads **stock**) |
| Strength | **λ = 3.5** |
| Directions | k=1 refusal direction |
| Edited tensors | 33 |
| Scripts | [`scripts/project_wob.py`](scripts/project_wob.py), [`scripts/compute_direction.py`](scripts/compute_direction.py) |
| Meta | [`results/reablit-2026-07-25/ABLIT_META.json`](results/reablit-2026-07-25/ABLIT_META.json) |

Balance probe: `scripts/probe_balance.py` · speed: `scripts/bench_c1.py` · real tasks: `scripts/bench_real_tasks.py`.

---

## Repo layout (Spec-Kit + recipe)

```
.specify/           # GitHub Spec Kit (constitution, templates, workflows)
.github/            # Spec Kit agent prompts + agents
AGENTS.md           # ONE-SHOT agent contract (start here for agents)
RESPONSIBLE_USE.md  # Required agreement for ablit weights
CREDITS.md          # Full attribution
recipe-2x/          # Vendored MiaAI-Lab 2× DGX Spark package (+ Anemll image pin)
patches/            # Key patches (transparency)
scripts/            # one-shot setup, ablit tools, benches
results/            # Published bench artifacts
docs/               # Extra notes
```

---

## License

- **Scripts / docs in this repo:** MIT (see `LICENSE`), except files under `recipe-2x/` that retain MiaAI / upstream headers.
- **vLLM / DSpark / patches:** Apache-2.0 lineage from upstream.
- **Model weights:** DeepSeek model license + your acceptance of `RESPONSIBLE_USE.md`.
- **Anemll image / CUDA / NCCL / FlashInfer:** their respective terms.

---

## Citation

```text
Keys (drowzeys). keys-vllm-0.25.2 (Anemll/MiaAI_lab) DSV4F+DSpark+(100% Abliterated) on Dual DGX-Sparks, 2026.
Built on Anemll/dspark-vllm-gx10 and MiaAI-Lab/DeepSeek-v4-Flash-DSpark-2x-DGX-Spark.
```
