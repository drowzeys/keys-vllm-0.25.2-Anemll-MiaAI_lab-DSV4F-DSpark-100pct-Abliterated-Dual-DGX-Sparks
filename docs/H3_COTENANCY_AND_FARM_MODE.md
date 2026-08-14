# Running MiniMax-H3 beside this DSV4F serve — co-tenancy & render-farm mode

The dual-Spark DSV4F serve this repo describes co-exists with MiniMax-H3 video
rendering on the same pair. Full tooling and docs live in the companion repo
(**keys-DGX-Sparkticus-Ultimate-Power-Pack-Unleashed**); this page covers what a
DSV4F operator must know.

## Co-tenancy (both services live)

- DS4 first, H3 second — always. `GPU_MEMORY_UTILIZATION=0.76` with
  `MAX_MODEL_LEN=909312` leaves the H3 co-tenant its working slice; H3 launches with
  `--disable-pinned-memory --reserve-vram 48 --vram-headroom 10`.
- Make the RENDER the OOM victim, never the serve: earlyoom + ComfyUI under
  `choom -n 800`, DS4 container procs at `oom_score_adj -600`. See the Power Pack's
  `deploy/MEMORY_BUDGET.md` for per-head-profile utilization tables.
- Measured co-tenancy tax on H3 renders: ~+70% per span vs a free node.

## Render-farm mode (quality renders: DS4 paused)

Full-precision (bf16-resident) H3 rendering needs the whole 121 GB — the serve and
the render trade places:

```bash
# in the Power Pack checkout:
bash deploy/keyspark/farm-mode.sh enter   # stop H3+DS4, relaunch H3 with the node
# ... render ...
bash deploy/keyspark/farm-mode.sh exit    # ordered restore (see pitfall below)
```

## THE RESTORE PITFALL (learned the hard way)

Bringing DS4 back while the H3 co-tenant still holds models makes the vLLM worker
CRASH at init (WorkerProc initialization failure during the startup memory profile) —
a ComfyUI `/free` is NOT sufficient. The only reliable restore is fully ordered:
**teardown everything → DS4 first → wait for `/v1/models` healthy → H3 last.**
`farm-mode.sh exit` encodes exactly this.


## Continuation-chain rendering (v6 pipeline)

For continuous-take productions (latent-carried clip chains, world-morph shots), the
full sealed stack, driver, and five field findings live in the Power Pack repo:
[`docs/H3_INFINITE_CONTINUATION_V6.md`](https://github.com/drowzeys/keys-DGX-Sparkticus-Ultimate-Power-Pack-Unleashed-Dual-DGX-Sparks-Needed/blob/main/docs/H3_INFINITE_CONTINUATION_V6.md).
Co-tenancy note: chains need bf16-resident nodes (farm mode on the DS4 pair, or any
co-tenant-free GB10); ESRGAN upscale passes are light and can run co-tenant.
