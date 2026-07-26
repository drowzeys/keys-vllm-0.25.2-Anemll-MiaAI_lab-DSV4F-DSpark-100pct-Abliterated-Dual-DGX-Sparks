#!/usr/bin/env python3
"""Default speed bench for TR3 ablit serve — REAL TASKS only.

Primary metrics: list, essay, reading (C1 and optional C4).
Count is opt-in diagnostic (--include-count); never the sole win condition.

Usage:
  python3 bench_real_tasks.py
  python3 bench_real_tasks.py --conc 1 4 --out results.json
  python3 bench_real_tasks.py --include-count   # add count diagnostic
"""
from __future__ import annotations

import argparse
import json
import re
import statistics
import subprocess
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

import requests

# Primary real workloads — always run these.
TASKS_PRIMARY = {
    "list": (
        "List 40 common English words, one per line, numbered 1-40. No other text.",
        256,
    ),
    "essay": (
        "Write a short essay (~250 words) on why cities need public parks. "
        "No title, just the essay.",
        320,
    ),
    "reading": (
        "In 6-8 sentences, explain how prefix caching speeds up LLM serving "
        "for multi-agent systems that share a system prompt.",
        256,
    ),
}

# Diagnostic only — high-accept ceiling, not product metric.
TASK_COUNT = (
    "Count from 1 to 40, one integer per line. No other text.",
    128,
)

PRIMARY_ORDER = ("list", "essay", "reading")


def one_req(
    url: str,
    model: str,
    prompt: str,
    max_tokens: int,
    temp: float = 0.0,
    enable_thinking: bool = False,
) -> dict:
    t0 = time.perf_counter()
    r = requests.post(
        f"{url}/v1/chat/completions",
        json={
            "model": model,
            "messages": [{"role": "user", "content": prompt}],
            "max_tokens": max_tokens,
            "temperature": temp,
            "stream": False,
            "chat_template_kwargs": {"enable_thinking": enable_thinking},
        },
        timeout=600,
    )
    dt = time.perf_counter() - t0
    r.raise_for_status()
    data = r.json()
    usage = data.get("usage") or {}
    out = usage.get("completion_tokens") or 0
    text = (data.get("choices") or [{}])[0].get("message", {}).get("content") or ""
    return {
        "wall_s": dt,
        "completion_tokens": out,
        "tok_s": (out / dt) if dt > 0 and out else 0.0,
        "preview": text[:120].replace("\n", " "),
    }


def accept_metrics(container: str = "glm_tr3_ablit_mtp", n: int = 8) -> list[dict]:
    try:
        out = subprocess.check_output(
            [
                "bash",
                "-lc",
                f"docker logs {container} 2>&1 | grep 'SpecDecoding metrics' | tail -{n}",
            ],
            text=True,
            timeout=30,
        )
    except Exception:
        return []
    rows = []
    for line in out.splitlines():
        m = re.search(
            r"Mean acceptance length: ([0-9.]+).*Avg Draft acceptance rate: ([0-9.]+)%",
            line,
        )
        if m:
            rows.append(
                {"accept_len": float(m.group(1)), "accept_pct": float(m.group(2))}
            )
    return rows


def bench_task_c1(
    url: str,
    model: str,
    name: str,
    prompt: str,
    max_tokens: int,
    warmup: int,
    runs: int,
    container: str,
) -> dict:
    print(f"--- {name} (C1) ---")
    for _ in range(warmup):
        try:
            one_req(url, model, prompt, min(max_tokens, 64))
        except Exception as e:
            print(f"  warmup err: {e}")
    xs, toks, prev = [], [], ""
    for i in range(runs):
        o = one_req(url, model, prompt, max_tokens)
        xs.append(o["tok_s"])
        toks.append(o["completion_tokens"])
        prev = o["preview"]
        print(
            f"  run{i}: {o['tok_s']:6.2f} tok/s  ct={o['completion_tokens']:3d}  "
            f"{o['wall_s']:5.2f}s  | {prev}"
        )
    acc = accept_metrics(container, n=max(runs + 2, 6))
    al = [a["accept_len"] for a in acc[-runs:]] if acc else []
    ap = [a["accept_pct"] for a in acc[-runs:]] if acc else []
    row = {
        "samples_tps": [round(x, 2) for x in xs],
        "median_tps": round(statistics.median(xs), 2) if xs else None,
        "best_tps": round(max(xs), 2) if xs else None,
        "mean_completion_tokens": round(statistics.mean(toks), 1) if toks else None,
        "accept_len_median": round(statistics.median(al), 2) if al else None,
        "accept_pct_median": round(statistics.median(ap), 1) if ap else None,
        "preview": prev,
        "role": "diagnostic" if name == "count" else "primary",
    }
    print(
        f"  => med {row['median_tps']} best {row['best_tps']}  "
        f"accept_len~{row['accept_len_median']} accept%~{row['accept_pct_median']}"
    )
    return row


def bench_task_cN(
    url: str,
    model: str,
    name: str,
    prompt: str,
    max_tokens: int,
    conc: int,
    runs: int,
) -> dict:
    print(f"--- {name} (C{conc}) ---")
    samples = []
    for run in range(runs):
        t0 = time.perf_counter()
        with ThreadPoolExecutor(max_workers=conc) as ex:
            futs = [
                ex.submit(one_req, url, model, prompt, max_tokens) for _ in range(conc)
            ]
            outs = [f.result() for f in as_completed(futs)]
        wall = time.perf_counter() - t0
        total_tok = sum(o["completion_tokens"] for o in outs)
        agg = total_tok / wall if wall > 0 else 0.0
        per = [o["tok_s"] for o in outs]
        samples.append(
            {
                "aggregate_tok_s": agg,
                "per_stream_mean": statistics.mean(per) if per else 0.0,
                "total_tok": total_tok,
                "wall_s": wall,
            }
        )
        print(
            f"  run{run}: agg {agg:6.2f} tok/s  per_mean {statistics.mean(per):5.2f}  "
            f"wall {wall:.2f}s"
        )
    aggs = [s["aggregate_tok_s"] for s in samples]
    return {
        "samples": samples,
        "median_aggregate_tok_s": round(statistics.median(aggs), 2) if aggs else None,
        "best_aggregate_tok_s": round(max(aggs), 2) if aggs else None,
        "role": "diagnostic" if name == "count" else "primary",
    }


def main() -> None:
    ap = argparse.ArgumentParser(
        description="Real-task speed bench (list/essay/reading). Count is opt-in only."
    )
    ap.add_argument("--url", default="http://127.0.0.1:8000")
    ap.add_argument("--model", default="")
    ap.add_argument("--warmup", type=int, default=1)
    ap.add_argument("--runs", type=int, default=4)
    ap.add_argument(
        "--conc",
        type=int,
        nargs="+",
        default=[1],
        help="Concurrency levels. C1 always; add 4 for C4 aggregate.",
    )
    ap.add_argument(
        "--include-count",
        action="store_true",
        help="Also run count (diagnostic ceiling only).",
    )
    ap.add_argument(
        "--only-primary",
        action="store_true",
        default=True,
        help="(default) only list/essay/reading",
    )
    ap.add_argument(
        "--container",
        default="glm_tr3_ablit_mtp",
        help="Docker name for SpecDecoding log scrape",
    )
    ap.add_argument(
        "--out",
        default="",
        help="JSON output path (default under ~/tr3-ablit-dflash/)",
    )
    args = ap.parse_args()

    try:
        models = requests.get(f"{args.url}/v1/models", timeout=10).json()["data"]
        if models:
            if not args.model:
                args.model = models[0]["id"]
            print(
                "model:",
                args.model,
                "max_model_len:",
                models[0].get("max_model_len"),
            )
    except Exception as e:
        print("models probe failed:", e)
        if not args.model:
            raise SystemExit("no model id and /v1/models failed")

    tasks = dict(TASKS_PRIMARY)
    if args.include_count:
        tasks["count"] = TASK_COUNT

    # Order: primary first, count last
    order = [n for n in PRIMARY_ORDER if n in tasks]
    if "count" in tasks:
        order.append("count")

    print(
        "\n*** PRIMARY METRICS: list / essay / reading ***\n"
        "    count (if present) is diagnostic only — not a win condition.\n"
    )

    c1: dict = {}
    cN: dict = {}
    for name in order:
        prompt, mt = tasks[name]
        if 1 in args.conc:
            c1[name] = bench_task_c1(
                args.url,
                args.model,
                name,
                prompt,
                mt,
                args.warmup,
                args.runs,
                args.container,
            )
        for c in args.conc:
            if c <= 1:
                continue
            cN.setdefault(name, {})[f"C{c}"] = bench_task_cN(
                args.url, args.model, name, prompt, mt, c, max(2, args.runs - 1)
            )

    print("\n" + "=" * 64)
    print(f"{'task':8} {'role':10} {'med':>7} {'best':>7} {'acc_len':>8} {'acc%':>6}")
    for name in order:
        v = c1.get(name, {})
        print(
            f"{name:8} {v.get('role','?'):10} "
            f"{(v.get('median_tps') or 0):7.2f} {(v.get('best_tps') or 0):7.2f} "
            f"{str(v.get('accept_len_median')):>8} {str(v.get('accept_pct_median')):>6}"
        )
    if cN:
        print("\nC4 (aggregate tok/s):")
        for name in order:
            for ck, v in (cN.get(name) or {}).items():
                print(
                    f"  {name:8} {ck}: med {v.get('median_aggregate_tok_s')}  "
                    f"best {v.get('best_aggregate_tok_s')}"
                )

    # Gate: report primary medians prominently
    primary_med = {
        n: (c1.get(n) or {}).get("median_tps") for n in PRIMARY_ORDER if n in c1
    }
    print("\nPRIMARY SCOREBOARD (use these for optimization decisions):")
    for n, m in primary_med.items():
        print(f"  {n}: {m} tok/s median C1")

    payload = {
        "note": "Primary: list/essay/reading. Count is diagnostic only.",
        "url": args.url,
        "model": args.model,
        "primary_tasks": list(PRIMARY_ORDER),
        "primary_c1_median_tps": primary_med,
        "c1": c1,
        "cN": cN,
        "ts": time.time(),
    }
    out = args.out or str(
        Path.home() / "tr3-ablit-dflash" / f"bench_real_{int(time.time())}.json"
    )
    Path(out).write_text(json.dumps(payload, indent=2))
    print(f"\nwrote {out}")


if __name__ == "__main__":
    main()
