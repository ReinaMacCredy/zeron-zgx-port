#!/usr/bin/env python3
import json, pathlib, re, statistics, sys

HERE = pathlib.Path(__file__).resolve().parent
RUNS = HERE.parents[3] / "target/zgx-dev71/runs"


def pct(xs, p):
    xs = sorted(xs)
    return xs[min(len(xs) - 1, int(p * len(xs)))] if xs else float("nan")


def frames(rid):
    run = RUNS / rid
    t = json.loads((run / "times.json").read_text())
    present, render_to_present, last_render = [], [], None
    for line in open(run / "stderr.log", errors="replace"):
        if not line.startswith("PRESENT "):
            continue
        p = line.split(" ", 3)
        try:
            at = float(p[1])
        except ValueError:
            continue
        if not t["t0"] <= at <= t["t1"]:
            continue
        if p[2] == "render":
            last_render = at
        elif p[2] == "base" and p[3].startswith("present"):
            present.append(at)
            if last_render is not None:
                render_to_present.append((at - last_render) * 1e3)
            last_render = None
    gaps = [(b - a) * 1e3 for a, b in zip(present, present[1:])]
    return {
        "frames": len(present),
        "p50": pct(gaps, 0.5),
        "p95": pct(gaps, 0.95),
        "p99": pct(gaps, 0.99),
        "render_p50": pct(render_to_present, 0.5),
        "render_p95": pct(render_to_present, 0.95),
    }


def load_proof(rid):
    lines = re.findall(r"BENCH now=\S+ rows=(\d+) offset=(\S+) ticks=(\d+)", (RUNS / rid / "stderr.log").read_text(errors="replace"))
    return lines[-1] if lines else None


def spread(xs):
    return f"{statistics.median(xs):.2f} [{min(xs):.2f}..{max(xs):.2f}]"


rows = [json.loads(l) for l in open(HERE / "results.jsonl")]
prefix = sys.argv[1] if len(sys.argv) > 1 else ""
rows = [r for r in rows if r["id"].startswith(prefix)]
print("| run | mode | Ginstr | Gcycles | cpu s | app rss MB | footprint MB | engine cpu s | rows,offset,ticks | window | load |")
print("|---|---|---|---|---|---|---|---|---|---|---|")
for r in rows:
    print(f"| {r['id']} | {r['mode']} | {r['instructions']/1e9:.2f} | {r['cycles']/1e9:.2f} | {r['cpu_user_s']+r['cpu_sys_s']:.2f} | {r['rss_mb']:.0f} | {r['footprint_mb']:.0f} | {r['engine_cpu_s']:.2f} | {load_proof(r['id'])} | {' '.join(r['window']).split(' x=')[0]} | {r['load'][0]:.0f}-{r['load'][1]:.0f} |")
print()
print("| run | mode | frames | gap p50 ms | gap p95 ms | gap p99 ms | render p50 ms | render p95 ms |")
print("|---|---|---|---|---|---|---|---|")
frame_rows = {}
for r in rows:
    if "+plog" not in r["mode"]:
        continue
    f = frames(r["id"])
    frame_rows.setdefault(r["mode"], []).append(f)
    print(f"| {r['id']} | {r['mode']} | {f['frames']} | {f['p50']:.2f} | {f['p95']:.2f} | {f['p99']:.2f} | {f['render_p50']:.2f} | {f['render_p95']:.2f} |")
print()
print("median [min..max] by arm")
print("| arm | runs | Ginstr | Gcycles | cpu s | rss MB | footprint MB |")
print("|---|---|---|---|---|---|---|")
modes = []
for r in rows:
    if r["mode"] not in modes:
        modes.append(r["mode"])
for mode in sorted(modes):
    m = [r for r in rows if r["mode"] == mode]
    print(
        f"| {mode} | {len(m)} | {spread([r['instructions']/1e9 for r in m])} | {spread([r['cycles']/1e9 for r in m])} | "
        f"{spread([r['cpu_user_s']+r['cpu_sys_s'] for r in m])} | {spread([r['rss_mb'] for r in m])} | {spread([r['footprint_mb'] for r in m])} |"
    )
print()
print("| arm | frames | gap p50 | gap p95 | gap p99 | render p95 |")
print("|---|---|---|---|---|---|")
for mode, fs in sorted(frame_rows.items()):
    print(
        f"| {mode} | {spread([f['frames'] for f in fs])} | {spread([f['p50'] for f in fs])} | {spread([f['p95'] for f in fs])} | "
        f"{spread([f['p99'] for f in fs])} | {spread([f['render_p95'] for f in fs])} |"
    )
