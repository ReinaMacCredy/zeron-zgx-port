#!/usr/bin/env python3
import json, os, subprocess, sys
spec = json.load(open(sys.argv[1])); extra_env = json.loads(sys.argv[2]); calls = json.loads(sys.argv[3])
env = {k: v for k, v in os.environ.items() if not k.startswith(("ZERON_", "CLAUDE_", "CODEX_"))}
env.update(extra_env); env.update(spec.get("env") or {})
p = subprocess.Popen([spec["command"], *spec["args"]], env=env, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, text=True)
def send(m): p.stdin.write(json.dumps(m) + "\n"); p.stdin.flush()
def recv(i):
    while True:
        m = json.loads(p.stdout.readline())
        if m.get("id") == i: return m
send({"jsonrpc":"2.0","id":0,"method":"initialize","params":{"protocolVersion":"2024-11-05","capabilities":{},"clientInfo":{"name":"u5","version":"0"}}}); recv(0)
send({"jsonrpc":"2.0","method":"notifications/initialized"})
send({"jsonrpc":"2.0","id":1,"method":"tools/list","params":{}})
names = [t["name"] for t in recv(1)["result"]["tools"]]
print("command:", spec["command"], " ".join(spec["args"]))
print("env keys from the run:", sorted((spec.get("env") or {}).keys()))
print("tools listed: app_inspect" , "app_inspect" in names, "app_drive", "app_drive" in names)
for n, (tool, args) in enumerate(calls, 2):
    send({"jsonrpc":"2.0","id":n,"method":"tools/call","params":{"name":tool,"arguments":args}})
    r = recv(n)["result"]
    print(f"\n>>> {tool} {json.dumps(args)}\nisError={r.get('isError')}")
    for c in r.get("content", []):
        print(c.get("text", c.get("type")))
p.stdin.close(); p.wait(timeout=10)
