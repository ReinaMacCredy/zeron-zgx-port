#!/usr/bin/env python3
"""Drive `zeron mcp` against Dev 62's engine only. usage: mcp_drive.py <tool> '<json args>' [...]"""
import json, os, subprocess, sys
ROOT = "/Users/reinamaccredy/Code/zeron-fork"
LAB = os.environ.get("LAB")
PORT = "49892" if LAB else "49862"
BASE = f"{ROOT}/target/zgx-dev62/keep" if LAB else f"{ROOT}/target/zgx-dev62"
env = dict(os.environ, ZERON_DATA_DIR=f"{BASE}/data", ZERON_IPC_PORT=PORT, HOME=f"{BASE}/home")
chat = os.environ.get("CHAT", "ee304b65-506b-4895-ab71-44c6fbb1415e")
p = subprocess.Popen([f"{ROOT}/target/debug/zeron", "mcp", "--chat", chat, "--port", PORT], stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE, env=env, text=True)
def send(o):
    p.stdin.write(json.dumps(o) + "\n"); p.stdin.flush()
def recv():
    return json.loads(p.stdout.readline())
send({"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2024-11-05","capabilities":{},"clientInfo":{"name":"u7","version":"0"}}}); recv()
send({"jsonrpc":"2.0","method":"notifications/initialized"})
args = sys.argv[1:]
i = 2
while args:
    tool, a = args[0], json.loads(args[1]); args = args[2:]
    if tool == "tools/list":
        send({"jsonrpc":"2.0","id":i,"method":"tools/list"})
        r = recv(); print([t["name"] for t in r["result"]["tools"]])
    else:
        send({"jsonrpc":"2.0","id":i,"method":"tools/call","params":{"name":tool,"arguments":a}})
        r = recv()
        for c in r.get("result",{}).get("content",[]):
            print(c.get("text","")[:6000])
        if "error" in r: print("ERR", r["error"])
    i += 1
p.stdin.close(); p.wait(timeout=5)
