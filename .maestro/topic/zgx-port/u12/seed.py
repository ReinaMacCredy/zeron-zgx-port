#!/usr/bin/env python3
# seed.py <port> <data_dir> curated|stress [n]
import json, subprocess, sys, time, uuid, os
PROBE = "/Users/reinamaccredy/Code/zeron-fork/target/debug/examples/rpc_probe"
port, data, kind = sys.argv[1], sys.argv[2], sys.argv[3]
N = int(sys.argv[4]) if len(sys.argv) > 4 and kind not in ("drop","one") else 1000
URL = f"ws://127.0.0.1:{port}"
env = dict(os.environ)
for k in ("ZERON_APP","ZERON_DATA_DIR","ZERON_EDGE_URL","ZERON_IPC_PORT","ZERON_MANAGED_ENGINE","ZERON_ORIGIN","ZERON_WORKOS_CLIENT_ID"):
    env.pop(k, None)
tok = os.path.join(data, "ipc-token")
if os.path.exists(tok):
    env["ZERON_IPC_TOKEN_FILE"] = tok
    env["ZERON_IPC_TOKEN"] = open(tok).read().strip()
def call(method, params):
    out = subprocess.run([PROBE, URL, method, json.dumps(params)], capture_output=True, text=True, env=env)
    if out.returncode != 0:
        sys.exit(f"{method} failed: {out.stderr.strip()}")
    return json.loads(out.stdout) if out.stdout.strip() else None
dev = call("LocalDevice", {})
device = dev["deviceId"] if "deviceId" in dev else dev["id"]
root = f"/tmp/u12-seed"
def space(sid, name):
    os.makedirs(f"{root}/{name}", exist_ok=True)
    call("Mutate", {"op":"createSpace","spaceId":sid,"deviceId":device,"path":f"{root}/{name}","name":name,"gitDetected":True})
CFG = lambda h: {"harness":h,"model":None,"reasoning":None,"modelOptions":{},"sandbox":"workspace-write"}
def chat(cid, sid, title, harness="mock", branch=None, cwd=None, by=None):
    p = {"op":"createChat","chatId":cid,"config":CFG(harness)}
    if sid: p["spaceId"]=sid; p["cwd"]=cwd or f"{root}/{sid}"
    else: p["deviceId"]=device
    if branch: p["branch"]=branch
    if by: p["createdByChatId"]=by
    call("Mutate", p)
    call("Mutate", {"op":"renameChat","chatId":cid,"title":title})
def run(cid, prompt, sid=None):
    call("QueueCommand", {"chatId":cid,"command":{"kind":"run","messageId":str(uuid.uuid4()),"request":{"prompt":prompt,"cwd":f"{root}/{sid or ''}","sandbox":"workspace-write","autoApprove":True,"attachments":[],"harness":"mock","model":None,"reasoning":None,"resume":None,"worktree":None,"branch":None,"modelOptions":{}}}})
if kind == "one":
    chat(sys.argv[4],"atlas","Second working chat","mock")
    run(sys.argv[4],"DOWORK","atlas")
    sys.exit(0)
if kind == "drop":
    for cid in sys.argv[4:]:
        try:
            call("Mutate", {"op":"deleteChat","chatId":cid})
        except SystemExit as e:
            print(e)
    sys.exit(0)
if kind == "status":
    # Every chat here is the mock's: a queued prompt on a real harness's chat runs a real model.
    for cid,sid,title,prompt in (
      ("m-w","atlas","Working on the parser","DOWORK"),
      ("m-a","atlas","Asking which scope","DOASK"),
      ("m-f","borealis","Failed migration run","DOFAIL"),
      ("m-d","cedar","Finished, not seen yet","DODONE"),
      ("m-n",None,"Loose chat working","DOWORK"),
    ):
        chat(cid,sid,title,"mock")
        run(cid,prompt,sid)
    chat("m-c","atlas","Opened by another chat","mock",by="c-a1")
    print("status")
    sys.exit(0)
if kind == "curated":
    for sid,name in (("atlas","atlas"),("borealis","borealis"),("cedar","cedar")):
        space(sid,name)
    plan = [
     ("c-a1","atlas","Fix the login redirect bug","claude-code","fix/login"),
     ("c-a2","atlas","Port the settings page to the new shell","codex","feat/settings"),
     ("c-a3","atlas","A very long title that will certainly not fit inside a sidebar row at its narrowest width","claude-code",None),
     ("c-b1","borealis","Benchmark sidebar render","codex","main"),
     ("c-b2","borealis","Write the migration script","claude-code",None),
     ("c-c1","cedar","Plan the v2 release","claude-code","release/v2"),
     ("c-n1",None,"Quick question about rust lifetimes","claude-code",None),
     ("c-n2",None,"Draft the release notes","codex",None),
    ]
    for cid,sid,title,h,b in plan:
        chat(cid,sid,title,h,b)
    print("curated", len(plan))
else:
    space("stress","stress")
    space("stress2","stress2")
    for i in range(N):
        chat(f"s-{i:04d}", ("stress2" if i%5==0 else "stress"), f"Stress session {i:04d} with a reasonably long title", "claude-code" if i%2 else "codex", f"branch/{i%7}" if i%3 else None)
        if i%100==0: print(i, flush=True)
    print("stress", N)
