#!/usr/bin/env python3
"""One U6 measurement pass over Zeron Beta Dev 61: every condition, round robin. Writes JSONL."""
import json, statistics, subprocess, sys, time

Z = "/private/tmp/claude-501/-Users-reinamaccredy-Code-zeron-fork/e1e8f0cb-9248-4500-9fd3-98322f7a1570/scratchpad/z"
PID = "98489"
W = "/Users/reinamaccredy/Code/zeron-fork/target/zgx-dev61/wallpapers"
RUNS = int(sys.argv[1]) if len(sys.argv) > 1 else 3
OUT = sys.argv[2]
IDLE_S = int(sys.argv[3]) if len(sys.argv) > 3 else 30
ONLY = sys.argv[4].split(",") if len(sys.argv) > 4 else None


def z(*args, check=True):
    r = subprocess.run([Z, *args], capture_output=True, text=True, timeout=120)
    if check and r.returncode != 0:
        raise RuntimeError(f"{args}: {r.stderr[:300]}")
    return r.stdout


def set_state(name, value):
    z("set", json.dumps({"name": name, "value": value}))


def image(n):
    return {"path": f"{W}/w{n}.jpg", "name": f"w{n}.jpg", "w": 3840, "h": 3840, "x": 0.5, "y": 0.5, "zoom": 1}


def sleep(ms):
    z("sleep", json.dumps({"ms": ms}))


def conditions():
    def none():
        set_state("shell_wallpaper_plugin", "")
        set_state("shell_wallpaper", "none")

    def builtin(effect):
        def go():
            set_state("shell_wallpaper_effect", effect)
            set_state("shell_wallpaper_image", image(1))
            set_state("shell_wallpaper", "image")
            set_state("shell_wallpaper_plugin", "")

        return go

    def plugin(effect):
        def go():
            set_state("shell_wallpaper_plugin_effect", effect)
            set_state("current", "art/w1.jpg")
            set_state("shell_wallpaper_plugin", "zeron-wallpaper")

        return go

    def parallax(effect):
        def go():
            set_state("shell_wallpaper_plugin_effect", effect)
            set_state("shell_wallpaper_plugin", "parallax-scenes")

        return go

    all_ = {
        "none": none,
        "builtin-dither": builtin("dither"),
        "plugin-dither": plugin("dither"),
        "builtin-plain": builtin("none"),
        "plugin-plain": plugin("none"),
        "parallax-dither": parallax("dither"),
    }
    return {k: v for k, v in all_.items() if not ONLY or k in ONLY}


def swap_builtin():
    set_state("shell_wallpaper_image", image(2))
    sleep(700)
    set_state("shell_wallpaper_image", image(1))
    sleep(700)


def swap_plugin():
    set_state("current", "art/w2.jpg")
    sleep(700)
    set_state("current", "art/w1.jpg")
    sleep(700)


TAPE = "\n".join(
    f"{i * 8.33:.2f} pointer {-200 + (i * 400) / 119:.1f} {-120 + (i * 240) / 119:.1f} moved" for i in range(120)
)


def sidebar():
    z("click", json.dumps({"node": 'role:button "Toggle sidebar"'}))
    sleep(800)
    z("click", json.dumps({"node": 'role:button "Toggle sidebar"'}))
    sleep(800)


def pointer():
    z("replay", json.dumps({"node": "#shell-page", "tape": TAPE}))
    sleep(400)


def zoom():
    z("zoom", json.dumps({"to": "125%"}))
    sleep(600)
    z("zoom", json.dumps({"to": "reset"}))
    sleep(600)


def pct(xs, p):
    if not xs:
        return None
    xs = sorted(xs)
    return xs[min(len(xs) - 1, int(round(p / 100 * (len(xs) - 1))))]


def read_frames(a, b):
    raw = z("frames", json.dumps({"since": a, "until": b, "json": True, "n": 2000}))
    frames = json.loads(raw)
    summary = json.loads(z("frames", json.dumps({"since": a, "until": b, "json": True, "summary": True})))
    ends = [f["ended_ms"] for f in frames]
    gaps = [y - x for x, y in zip(ends, ends[1:])]
    burst = [g for g in gaps if g < 50]
    work = [f["frame_micros"] / 1000 for f in frames]
    cpu = [sum(ph["micros"] for ph in f.get("phases", []) if ph["phase"] not in ("present", "wait")) / 1000 for f in frames]
    present = [sum(ph["micros"] for ph in f.get("phases", []) if ph["phase"] == "present") / 1000 for f in frames]
    gpu = [f["gpu_micros"] / 1000 for f in frames if f.get("gpu_micros") is not None]
    return {
        "frames": len(frames),
        "work_p50": pct(work, 50),
        "work_p95": pct(work, 95),
        "work_max": max(work) if work else None,
        "cpu_p50": pct(cpu, 50),
        "cpu_p95": pct(cpu, 95),
        "present_p50": pct(present, 50),
        "present_p95": pct(present, 95),
        "gpu_p50": pct(gpu, 50),
        "gpu_p95": pct(gpu, 95),
        "gpu_n": len(gpu),
        "interval_p50": pct(burst, 50),
        "interval_p95": pct(burst, 95),
        "over_1.5": sum(1 for g in burst if g > 8.33 * 1.5),
        "longest_gap": max(gaps) if gaps else None,
        "late": summary.get("late") if isinstance(summary, dict) else None,
        "writes": sorted({w for f in frames for w in f.get("writes", [])})[:8],
        "notes": sorted({n[:90] for f in frames for n in f.get("notes", [])})[:4],
    }


seq = 0


def measure(name, fn):
    global seq
    seq += 1
    a, b = f"u6a{seq}", f"u6b{seq}"
    z("mark", json.dumps({"name": a}))
    fn()
    z("mark", json.dumps({"name": b}))
    return read_frames(a, b)


def ps():
    o = subprocess.run(["ps", "-o", "rss=,cputime=", "-p", PID], capture_output=True, text=True).stdout.split()
    m, s = o[1].split(":")
    return int(o[0]), int(m) * 60 + float(s)


def footprint():
    out = z("memory", json.dumps({"human": True}))
    keep = {}
    for line in out.splitlines():
        for label in ("process footprint", "gpu image textures", "gpu layers  ", "gpu device allocated", "luau zeron-wallpaper"):
            if line.startswith(label):
                keep[label.strip()] = line.split()[-2]
    return keep


def reloads():
    return z("reloads", check=False)[-200:]


conds = conditions()
with open(OUT, "a") as f:
    for run in range(1, RUNS + 1):
        for name, setup in conds.items():
            setup()
            sleep(1500)
            rec = {"run": run, "cond": name, "t": time.time(), "reload_before": reloads()}
            rss0, cpu0 = ps()
            rec["idle"] = measure("idle", lambda: sleep(IDLE_S * 1000))
            rss1, cpu1 = ps()
            rec["idle_cpu_s"] = round(cpu1 - cpu0, 3)
            rec["idle_s"] = IDLE_S
            rec["rss_kb"] = rss1
            rec["memory"] = footprint()
            rec["sidebar"] = measure("sidebar", sidebar)
            rec["pointer"] = measure("pointer", pointer)
            rec["zoom"] = measure("zoom", zoom)
            if name.startswith("builtin"):
                rec["swap"] = measure("swap", swap_builtin)
            elif name.startswith("plugin"):
                rec["swap"] = measure("swap", swap_plugin)
            rec["reload_after"] = reloads()
            rec["windows"] = z("windows").strip()[:60]
            rec["errors"] = z("errors", check=False)[:200]
            f.write(json.dumps(rec) + "\n")
            f.flush()
            print(run, name, "idle frames", rec["idle"]["frames"], "cpu", rec["idle_cpu_s"], "rss", rss1, flush=True)
