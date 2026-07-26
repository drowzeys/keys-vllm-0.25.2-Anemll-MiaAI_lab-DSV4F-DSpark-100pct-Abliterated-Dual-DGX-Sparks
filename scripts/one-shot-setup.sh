#!/usr/bin/env bash
# One-shot helper: pull Anemll image, hint HF download, prepare MiaAI env.
# Full dual-node start still requires fabric IPs in recipe-2x/.env.dspark.
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
RECIPE="$ROOT/recipe-2x"
IMAGE="${DSPARK_VLLM_IMAGE:-ghcr.io/anemll/dspark-vllm-gx10:0.1.1}"
HF_REPO="${HF_REPO:-drowzeys/keys-vllm-0.25.2-Anemll-MiaAI_lab-DSV4F-DSpark-100pct-Abliterated-Dual-DGX-Sparks}"
MODEL_DIR="${MODEL_DIR:-$HOME/models/dsv4-flash-dspark-abliterated-100}"

echo "== keys-vllm-0.25.2 (Anemll/MiaAI_lab) DSV4F+DSpark+(100% Abliterated) =="
echo "Credits: Anemll image + MiaAI-Lab 2x recipe. Keys ablit layer only."
echo
echo "Read: $ROOT/RESPONSIBLE_USE.md  and  $ROOT/AGENTS.md"
echo

if [[ ! -d "$RECIPE" ]]; then
  echo "Missing recipe-2x/ (MiaAI vendored package)." >&2
  exit 1
fi

echo "[1/4] Pull Anemll prebuild: $IMAGE"
docker pull "$IMAGE"

echo "[2/4] Hugging Face weights → $MODEL_DIR"
if [[ -f "$MODEL_DIR/config.json" ]]; then
  echo "  weights already present at $MODEL_DIR"
else
  if command -v hf >/dev/null 2>&1; then
    echo "  downloading $HF_REPO (requires gated access)..."
    hf download "$HF_REPO" --local-dir "$MODEL_DIR" || {
      echo "  HF download failed — request access / accept RESPONSIBLE_USE gate, then re-run." >&2
      exit 2
    }
  else
    echo "  'hf' CLI not found. Install huggingface_hub and run:"
    echo "    hf download $HF_REPO --local-dir $MODEL_DIR"
    exit 2
  fi
fi

echo "[3/4] Prepare .env.dspark from example (if missing)"
if [[ ! -f "$RECIPE/.env.dspark" ]]; then
  cp "$RECIPE/.env.dspark.example" "$RECIPE/.env.dspark"
  # gentle defaults for ablit + Anemll
  {
    echo ""
    echo "# --- keys one-shot defaults (edit fabric IPs!) ---"
    echo "DSPARK_VLLM_IMAGE=$IMAGE"
    echo "DSPARK_MODEL_HOST=$MODEL_DIR"
    echo "GPU_MEMORY_UTILIZATION=0.85"
    echo "MAX_MODEL_LEN=1048576"
  } >> "$RECIPE/.env.dspark"
  echo "  wrote $RECIPE/.env.dspark — EDIT MASTER_ADDR / WORKER_HOST / NCCL_* / VLLM_HOST_IP"
else
  echo "  existing $RECIPE/.env.dspark left unchanged"
fi

echo "[4/4] Next steps"
echo "  1. Edit fabric settings in $RECIPE/.env.dspark on HEAD and WORKER"
echo "  2. Mirror checkout + image + weights on the worker node"
echo "  3. From HEAD:  cd $RECIPE && ./start-deepseek-v4-flash-dspark.sh"
echo "  4. Smoke:      curl -sS http://127.0.0.1:8888/v1/models"
echo
echo "Agent contract: $ROOT/AGENTS.md"
echo "Done (local prep). Dual-node start requires your RoCE IPs."
