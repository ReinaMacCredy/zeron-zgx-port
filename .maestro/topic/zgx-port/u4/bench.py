#!/usr/bin/env python3
import json, os, re, signal, socket, statistics, subprocess, sys, threading, time, pathlib
HERE = pathlib.Path(__file__).resolve().parent
REPO = HERE.parents[3]
N = 71
PORT = 49800 + N
LAB = REPO / "target" / f"zgx-dev{N}"
PROBE = REPO / "target/debug/examples/rpc_probe"
CHAT = "b1000000-0000-4000-8000-000000000001"
SPACE = "b2000000-0000-4000-8000-000000000001"
SETTLE_S, MEASURE_S = 15, 60
sys.path.insert(0, str(HERE))
import rusage
STRIP = {"ZERON_APP","ZERON_DATA_DIR","ZERON_EDGE_URL","ZERON_IPC_PORT","ZERON_MANAGED_ENGINE","ZERON_ORIGIN",
         "ZERON_WORKOS_CLIENT_ID","ZERON_PROJECT_ROOT","ZERON_IPC_TOKEN","ZERON_IPC_TOKEN_FILE","ZERON_RUN_SECRET",
         "ZGX_INSPECT_SOCKET","ZGX_PROFILE","ZGX_LAYOUT_WARNINGS","CLAUDE_CONFIG_DIR","CODEX_HOME"}
def env_for(run, extra=None):
    e = {k: v for k, v in os.environ.items() if k not in STRIP}
    e.update(ZERON_DEV_APP_NAME=f"Zeron Beta Dev {N}", ZERON_ZGX_ENGINE_PORT=str(PORT), ZERON_ZGX_ENGINE_DATA=str(run/"data"),
             ZERON_ZGX_ENGINE_HOME=str(run/"home"), ZERON_ZGX_ENGINE_BIN=str(LAB/"zeron-engine"), ZERON_ZGX_EDGE="http://127.0.0.1:9",
             ZERON_ZGX_NO_BROWSER="1", ZERON_ZGX_MOCK="1", ZERON_MOCK_DELAY_MS="300", ZERON_MOCK_SCRIPT=str(HERE/"mock.json"),
             ZERON_ZGX_UI=str(LAB/"frozen/ui"), ZGX_RENDER_WHEN_COVERED="1", HOME=str(run/"apphome"))
    e.update(extra or {})
    return e
def rpc(run, method, params):
    r = subprocess.run([PROBE, f"ws://127.0.0.1:{PORT}", method, json.dumps(params)], capture_output=True, text=True,
                       env=dict(os.environ, ZERON_DATA_DIR=str(run/"data")), timeout=30)
    if r.returncode: raise RuntimeError(f"{method}: {r.stderr[:400]}")
    return json.loads(r.stdout) if r.stdout.strip() else None
def wait_port(t=40):
    end = time.time() + t
    while time.time() < end:
        try:
            socket.create_connection(("127.0.0.1", PORT), 0.5).close(); return True
        except OSError: time.sleep(0.25)
    raise RuntimeError("engine did not answer")
def run_cmd(prompt):
    return {"kind":"run","messageId":os.popen("uuidgen").read().strip().lower(),
            "request":{"prompt":prompt,"model":None,"reasoning":None,"modelOptions":{},"cwd":str(LAB/"proj"),
                       "sandbox":"workspace-write","autoApprove":True,"resume":None}}
def start(run, inspect, extra=None):
    (run/"apphome").mkdir(parents=True, exist_ok=True)
    log = open(run/"stderr.log", "wb")
    argv = [str(LAB/"zeron-zgx"), "main"] + (["--inspect"] if inspect else [])
    return subprocess.Popen(argv, env=env_for(run, extra), stdout=log, stderr=log, stdin=subprocess.DEVNULL, cwd=str(LAB), start_new_session=True)
def stop(run, app):
    app.send_signal(signal.SIGTERM)
    try: app.wait(15)
    except subprocess.TimeoutExpired:
        app.kill(); app.wait()
    try:
        pid = int((run/"data/engine.lock").read_text().strip())
        os.kill(pid, signal.SIGTERM)
        for _ in range(40):
            try: os.kill(pid, 0); time.sleep(0.25)
            except ProcessLookupError: break
    except (FileNotFoundError, ValueError, ProcessLookupError): pass
def setup():
    LAB.mkdir(exist_ok=True)
    subprocess.run(["cp","-c",str(REPO/"target/debug/zeron-engine"),str(LAB/"zeron-engine")],check=True)
    subprocess.run(["cp","-c",str(REPO/"apps/zgx/target/release/zeron-zgx"),str(LAB/"zeron-zgx")],check=True)
    proj = LAB/"proj"
    if not proj.exists():
        proj.mkdir()
        subprocess.run("git init -q && git -c user.name=b -c user.email=b@b commit -q --allow-empty -m x", shell=True, cwd=proj, check=True)
    (LAB/"frozen").mkdir(exist_ok=True)
    subprocess.run([sys.executable, str(HERE/"freeze_ui.py"), str(REPO), str(LAB/"frozen"), CHAT], check=True)
    run = LAB/"seed"
    run.mkdir(exist_ok=True)
    app = start(run, False)
    try:
        wait_port(); time.sleep(3)
        dev = rpc(run, "LocalDevice", {})
        dev_id = dev["deviceId"] if isinstance(dev, dict) and "deviceId" in dev else dev.get("id")
        rpc(run, "Mutate", {"op":"createSpace","spaceId":SPACE,"deviceId":dev_id,"path":str(proj)})
        rpc(run, "Mutate", {"op":"createChat","chatId":CHAT,"spaceId":SPACE,"config":{"harness":"mock","model":"mock","reasoning":None,"sandbox":"workspace-write"}})
        rpc(run, "Mutate", {"op":"renameChat","chatId":CHAT,"title":"bench"})
        for n in range(8):
            rpc(run, "QueueCommand", {"chatId":CHAT,"command":run_cmd(f"seed{n}")})
            time.sleep(4)
        time.sleep(4)
    finally:
        stop(run, app)
def clone_seed(rid):
    run = LAB/"runs"/rid
    run.parent.mkdir(exist_ok=True)
    assert not run.exists(), run
    run.mkdir()
    for d in ("data","home"):
        subprocess.run(["cp","-cR",str(LAB/"seed"/d),str(run/d)],check=True)
    (run/"data/engine.lock").unlink(missing_ok=True)
    return run
class Client(threading.Thread):
    def __init__(self, path):
        super().__init__(daemon=True); self.path, self.replies, self.halt = path, [], False
    def run(self):
        s = socket.socket(socket.AF_UNIX); s.connect(self.path); f = s.makefile("r")
        while not self.halt:
            s.sendall(b'{"cmd":"frames","n":1}\n'); self.replies.append(f.readline()[:400]); time.sleep(1)
        s.close()
def stats(xs):
    xs = sorted(xs)
    q = lambda p: xs[min(len(xs)-1, int(p*len(xs)))] if xs else None
    return {"n": len(xs), "p50": q(.5), "p95": q(.95), "p99": q(.99), "max": xs[-1] if xs else None, "mean": statistics.fmean(xs) if xs else None}
def present_stats(path, t0, t1):
    by = {}
    for line in open(path, errors="replace"):
        if not line.startswith("PRESENT "): continue
        p = line.split(" ", 3)
        try: t = float(p[1])
        except ValueError: continue
        if not (t0 <= t <= t1): continue
        kind = p[2].rstrip(":") if len(p) > 2 else "?"
        by.setdefault(kind, []).append(t)
    return by
def one(rid, mode, seconds=MEASURE_S, extra=None):
    run = clone_seed(rid)
    base, plog = mode.split("+")[0], "+plog" in mode
    extra = dict(extra or {}, **({"ZGX_PRESENT_LOG": "1"} if plog else {}))
    app = start(run, base != "off", extra)
    client = None
    try:
        wait_port(); time.sleep(5)
        (run/"queue.json").write_text(json.dumps(rpc(run, "QueueCommand", {"chatId":CHAT,"command":run_cmd("stream")})))
        time.sleep(SETTLE_S)
        if base == "connected":
            sock = re.search(rb"devtools for \S+ at (\S+)", (run/"stderr.log").read_bytes()).group(1).decode()
            client = Client(sock); client.start()
        win = subprocess.run([str(HERE/"win"), str(app.pid)],capture_output=True,text=True).stdout.strip().splitlines()[-1:]
        load0 = os.getloadavg()[0]
        eng = int((run/"data/engine.lock").read_text().strip())
        r0, e0 = rusage.take(app.pid), rusage.take(eng)
        t0 = time.clock_gettime(time.CLOCK_UPTIME_RAW)
        time.sleep(seconds)
        t1 = time.clock_gettime(time.CLOCK_UPTIME_RAW)
        r1, e1 = rusage.take(app.pid), rusage.take(eng)
        load1 = os.getloadavg()[0]
        win2 = subprocess.run([str(HERE/"win"), str(app.pid)],capture_output=True,text=True).stdout.strip().splitlines()[-1:]
        if client: client.halt = True
        by = present_stats(run/"stderr.log", t0, t1)
        d = lambda k: r1[k] - r0[k]
        tb = 125/3
        res = {"id": rid, "mode": mode, "seconds": seconds, "window": win, "window_end": win2,
               "load": [load0, load1], "instructions": d("instructions"), "cycles": d("cycles"),
               "cpu_user_s": d("user")*tb/1e9, "cpu_sys_s": d("system")*tb/1e9, "runnable_s": d("runnable_time")*tb/1e9,
               "footprint_mb": r1["phys_footprint"]/1e6, "rss_mb": r1["ps_rss_kb"]/1024, "rss_start_mb": r0["ps_rss_kb"]/1024,
               "ps_cputime": [r0["ps_cputime"], r1["ps_cputime"]], "engine_cpu_s": ((e1["user"]-e0["user"])+(e1["system"]-e0["system"]))*tb/1e9,
               "present_kinds": {k: len(v) for k, v in by.items()},
               "stderr_bytes": (run/"stderr.log").stat().st_size,
               "writes": d("logical_writes")}
        (run/"times.json").write_text(json.dumps({"t0": t0, "t1": t1}))
        if client: res["client_replies"] = len(client.replies); res["client_sample"] = client.replies[-2:]
        return res
    finally:
        stop(run, app)
if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "setup": setup()
    elif cmd == "one": print(json.dumps(one(sys.argv[2], sys.argv[3], int(sys.argv[4]) if len(sys.argv) > 4 else MEASURE_S), indent=1))
    elif cmd == "series":
        out = HERE/"results.jsonl"
        for i, mode in enumerate(sys.argv[3:]):
            r = one(f"{sys.argv[2]}{i}-{mode}", mode)
            with open(out, "a") as f: f.write(json.dumps(r) + "\n")
            print(r["id"], r["instructions"], flush=True)
