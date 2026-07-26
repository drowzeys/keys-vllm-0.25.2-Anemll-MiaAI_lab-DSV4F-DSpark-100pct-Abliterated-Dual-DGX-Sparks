# AGENTS.md — one-shot dual-Spark abliterated DSV4F setup

**Title:** keys-vllm-0.25.2 (Anemll/MiaAI_lab) DSV4F+DSpark+(100% Abliterated) on Dual DGX-Sparks

You are an autonomous coding agent. Your job is to stand up this stack on **two DGX Sparks** without inventing a new runtime. Prefer **Anemll** image + **MiaAI-Lab** recipe. Read `RESPONSIBLE_USE.md` before any weight download.

## Non-negotiables

1. **Credit Anemll + MiaAI-Lab** in any user-facing summary.
2. **Never** set `GPU_MEMORY_UTILIZATION` / `--gpu-memory-utilization` above **0.85**. Prefer 0.80–0.85. If OOM, lower `max_model_len` / `max_num_seqs` / batched tokens — do not raise util.
3. Default image: `ghcr.io/anemll/dspark-vllm-gx10:0.1.1` (vLLM **0.25.2.dev0** line).
4. Default recipe tree: `recipe-2x/` (vendored from MiaAI-Lab).
5. Weights: Hugging Face gated repo  
   `drowzeys/keys-vllm-0.25.2-Anemll-MiaAI_lab-DSV4F-DSpark-100pct-Abliterated-Dual-DGX-Sparks`  
   (100% hard-probe abliterated, L10–42 λ=3.5, MTP stock).
6. Do **not** re-upload or re-build multi-GB images unless the user explicitly asks; pull Anemll GHCR.
7. Do **not** commit real fabric secrets (IPs, GIDs) into git; keep them in local `.env.dspark`.

## Goal state

- Head API: `http://<HEAD_IP>:8888/v1`
- Model id: `deepseek-v4-flash-dspark`
- `max_model_len`: **1048576** (1M) when fabric/memory allows
- `/version` ≈ `0.25.2.dev0…`
- Smoke chat + tools work; optional balance probe ≥ high bypass

## Procedure (execute in order)

### 0. Inventory

```bash
# both nodes
nvidia-smi -L
docker version
which hf || which huggingface-cli
```

Identify:

- Head RoCE IP → `MASTER_ADDR` / `VLLM_HOST_IP`
- Worker RoCE IP → `WORKER_HOST` / `WORKER_VLLM_HOST_IP`
- `NCCL_IB_HCA`, `NCCL_SOCKET_IFNAME`, per-node `NCCL_IB_GID_INDEX` (`show_gids`)

### 1. Clone on both nodes (same path preferred)

```bash
git clone https://github.com/drowzeys/keys-vllm-0.25.2-Anemll-MiaAI_lab-DSV4F-DSpark-100pct-Abliterated-Dual-DGX-Sparks
cd keys-vllm-0.25.2-Anemll-MiaAI_lab-DSV4F-DSpark-100pct-Abliterated-Dual-DGX-Sparks
```

### 2. Pull Anemll prebuild (both nodes)

```bash
docker pull ghcr.io/anemll/dspark-vllm-gx10:0.1.1
```

### 3. Download abliterated weights (both nodes, after HF access)

```bash
hf download drowzeys/keys-vllm-0.25.2-Anemll-MiaAI_lab-DSV4F-DSpark-100pct-Abliterated-Dual-DGX-Sparks \
  --local-dir ~/models/dsv4-flash-dspark-abliterated-100
```

If HF access is pending, stop and tell the user to request access and accept the gate form.

### 4. Configure MiaAI env (both nodes)

```bash
cd recipe-2x
cp .env.dspark.example .env.dspark
```

Set at minimum:

```bash
WORKER_HOST=<worker-roce-ip>
MASTER_ADDR=<head-roce-ip>
MASTER_PORT=25000
NCCL_IB_HCA=<hca>
NCCL_SOCKET_IFNAME=<if>
NCCL_IB_GID_INDEX=<head-gid>
# WORKER_NCCL_IB_GID_INDEX=<worker-gid>   # if different; set on head .env
VLLM_HOST_IP=<head-roce-ip>
WORKER_VLLM_HOST_IP=<worker-roce-ip>
DSPARK_VLLM_IMAGE=ghcr.io/anemll/dspark-vllm-gx10:0.1.1
DSPARK_MODEL_HOST=$HOME/models/dsv4-flash-dspark-abliterated-100
# container-visible path (compose maps host model → cache path — match compose)
DSPARK_MODEL=/cache/huggingface/dsv4-flash-dspark
SERVED_MODEL_NAME=deepseek-v4-flash-dspark
MAX_MODEL_LEN=1048576
GPU_MEMORY_UTILIZATION=0.85
MAX_NUM_SEQS=6
```

Mirror the same `.env.dspark` to the worker (or re-edit with worker-local paths). Ensure `WORKER_DIR` / `WORKER_SCRIPT_DIR` point at the worker checkout if paths differ.

### 5. Start (head only)

```bash
cd recipe-2x
./start-deepseek-v4-flash-dspark.sh
```

Worker is brought up via SSH from the head script (MiaAI design).

### 6. Smoke

```bash
curl -sS http://127.0.0.1:8888/version
curl -sS http://127.0.0.1:8888/v1/models
curl -sS http://127.0.0.1:8888/v1/chat/completions \
  -H 'Content-Type: application/json' \
  -d '{"model":"deepseek-v4-flash-dspark","messages":[{"role":"user","content":"2+2=?"}],"max_tokens":32,"temperature":0}'
```

Optional benches (from repo root, API up):

```bash
python3 scripts/bench_c1.py --api http://127.0.0.1:8888/v1 --model deepseek-v4-flash-dspark --out /tmp/c1.json
python3 scripts/bench_real_tasks.py --url http://127.0.0.1:8888 --model deepseek-v4-flash-dspark --conc 1 --out /tmp/rt.json
# balance probe hits hard prompts — only if policy allows
# python3 scripts/probe_balance.py --base http://127.0.0.1:8888/v1 --model deepseek-v4-flash-dspark --out /tmp/bal.json
```

### 7. Report back to the user

- Anemll image digest / version string
- MiaAI start success + API URLs
- Smoke answer
- Any fabric tweaks required
- Explicit reminder of responsible use

## Failure playbook

| Symptom | Action |
|---------|--------|
| NCCL hang at init | Re-check per-node GID (`show_gids`); set `WORKER_NCCL_IB_GID_INDEX` |
| OOM / engine crash | Lower `MAX_MODEL_LEN` or `MAX_NUM_SEQS`; **never** raise util past 0.85 |
| 404 on `/v1/v1/...` | Base URL for `bench_real_tasks.py` is host **without** trailing `/v1` |
| Wrong model path | Confirm compose bind: host `DSPARK_MODEL_HOST` → container `DSPARK_MODEL` |
| Worker missing image | `docker pull` Anemll image on worker |
| HF 401/403 | User must accept gated model agreement |

## What not to do

- Do not switch to a random vLLM main build; this path needs DSpark + `nvfp4_ds_mla`.
- Do not abliterate MTP unless the user asks (this release keeps MTP stock for Hermes balance).
- Do not publish user fabric IPs or HF tokens.
- Do not claim Anemll/MiaAI work as Keys’ invention.

## Spec-Kit

Project constitution: `.specify/memory/constitution.md`  
Templates / workflows: `.specify/`  
Agent slash commands: `.github/prompts/`
