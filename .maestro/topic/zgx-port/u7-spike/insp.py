#!/usr/bin/env python3
"""Dev 62's inspect socket (pid 920 only). `zeron app` lost its descriptor when a list pruned it.
usage: insp.py <cmd> '<json fields>'"""
import json, os, socket, sys
PID = os.environ.get("PID", "920")
path = os.environ["TMPDIR"].rstrip("/") + f"/zgx-inspect-501/{PID}.sock"
s = socket.socket(socket.AF_UNIX); s.settimeout(40); s.connect(path)
req = dict(json.loads(sys.argv[2]) if len(sys.argv) > 2 else {}); req["cmd"] = sys.argv[1]
s.sendall((json.dumps(req) + "\n").encode())
buf = b""
while not buf.endswith(b"\n"):
    c = s.recv(1 << 16)
    if not c: break
    buf += c
r = json.loads(buf)
if not r.get("ok"): print("ERR", r); sys.exit(1)
print(r.get("text") if r.get("text") is not None else json.dumps(r.get("data")))
if os.environ.get("RAW"): print(json.dumps({k:v for k,v in r.items() if k not in("text",)})[:500])
