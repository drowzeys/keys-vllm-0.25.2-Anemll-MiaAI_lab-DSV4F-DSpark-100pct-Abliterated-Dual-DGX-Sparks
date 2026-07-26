# Constitution — keys-vllm-0.25.2 Anemll/MiaAI DSV4F Abliterated Dual DGX-Spark

## Core principles

1. **Credit first.** Anemll (runtime image) and MiaAI-Lab (2× Spark packaging) are primary upstream. Keys contributes abliteration + agent packaging only.
2. **Reuse, don't reinvent.** Default to `ghcr.io/anemll/dspark-vllm-gx10:0.1.1` and `recipe-2x/` (MiaAI). Do not replace with stock vLLM main.
3. **GB10 memory discipline.** `gpu_memory_utilization` ≤ **0.85**. Prefer lowering context/seqs/batched tokens over raising util.
4. **Reproducibility.** Document exact image tag, env knobs, ablit meta (λ, layers, MTP policy), and bench artifacts under `results/`.
5. **Responsible abliteration.** Weights are gated. `RESPONSIBLE_USE.md` is mandatory. Never omit safety warnings in docs.
6. **Agent-first docs.** `AGENTS.md` must be sufficient for a coding agent to one-shot the dual-Spark bring-up.
7. **No secrets in git.** Fabric IPs, tokens, and local `.env.dspark` stay local.

## Engineering standards

- Shell scripts: `set -euo pipefail`, clear error messages.
- Python benches: pure tok/s = `(completion_tokens - 1) / (t_end - t_first)` when streaming; wall tok/s documented separately.
- `bench_real_tasks.py --url` takes base **without** `/v1`.
- Prefer `PYTHONUNBUFFERED=1` for long benches.

## Quality bar for changes

- Smoke: `/version`, `/v1/models`, short chat, optional tool call.
- Regression: C1 pure mean and real-tasks medians recorded when serve profile changes.
- Balance: hard-probe summary if ablit recipe changes.

## Out of scope

- Claiming ownership of Anemll or MiaAI code.
- Hosting multi-GB prebuilt images inside this git repo (pin GHCR digests instead).
- Raising util above 0.85 "to fit" longer context.
