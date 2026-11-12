#!/usr/bin/env python3
# usage: disk_writes.py <label> <port> <data-dir> <out.jsonl> [window_s]
# Logical bytes a running engine writes (proc_pid_rusage flavor 4, ri_logical_writes), per phase, plus which snapshots it rewrote.
import json, os, sqlite3, subprocess, sys, time, uuid, importlib.util
REPO="/Users/reinamaccredy/Code/zeron-fork"
spec=importlib.util.spec_from_file_location("rusage",f"{REPO}/.maestro/topic/zgx-port/u4/rusage.py"); ru=importlib.util.module_from_spec(spec); spec.loader.exec_module(ru)
label,port,data,out=sys.argv[1],int(sys.argv[2]),sys.argv[3],sys.argv[4]; WIN=int(sys.argv[5]) if len(sys.argv)>5 else 180
PROBE=f"{REPO}/target/u8-base/rpc_probe"
env={k:v for k,v in os.environ.items() if not k.startswith("ZERON_")}; env["ZERON_DATA_DIR"]=data; env["RPC_PROBE_TIMEOUT_SECS"]="5"
def call(m,p,stream=None):
    a=[PROBE,f"ws://127.0.0.1:{port}",m,json.dumps(p)]+(["--stream",str(stream)] if stream else [])
    r=subprocess.run(a,env=env,capture_output=True,text=True,timeout=60)
    return json.loads(r.stdout) if r.stdout.strip() else None
pid=int(open(f"{data}/engine.lock").read().strip())
db=f"{data}/profiles/local/docs.sqlite3"
def snaps():
    c=sqlite3.connect(f"file:{db}?mode=ro",uri=True,timeout=5)
    try: return {d:(s,l) for d,s,l in c.execute("select doc_id,saved_at,length(bytes) from snapshots")}
    except Exception as e: return {"error":(str(e),0)}
    finally: c.close()
def phase(name,win=WIN,settle=0):
    if settle: time.sleep(settle)
    r0=ru.take(pid); s0=snaps(); t0=time.time(); rewrites={}; prev=dict(s0)
    while time.time()-t0<win:
        time.sleep(1); now=snaps()
        for d,v in now.items():
            if prev.get(d)!=v: rewrites.setdefault(d,[0,0]); rewrites[d][0]+=1; rewrites[d][1]=v[1]
        prev=now
    r1=ru.take(pid); dt=time.time()-t0
    row=dict(label=label,phase=name,seconds=round(dt,1),logical_bytes=r1["logical_writes"]-r0["logical_writes"],diskio_bytes=r1["written"]-r0["written"],
             logical_per_min=round((r1["logical_writes"]-r0["logical_writes"])*60/dt),diskio_per_min=round((r1["written"]-r0["written"])*60/dt),
             cpu_s=round((r1["user"]+r1["system"]-r0["user"]-r0["system"])/1e9,2),snapshots=len(prev),
             largest=sorted(((v[1],k[:18]) for k,v in prev.items()),reverse=True)[:3],
             rewritten=sorted(((k[:18],)+tuple(v) for k,v in rewrites.items()),key=lambda x:-x[1])[:5])
    print(json.dumps(row),flush=True); open(out,"a").write(json.dumps(row)+"\n")
dev=call("LocalDevice",{}); dev=dev.get("deviceId") or dev.get("id")
proj=os.path.dirname(data.rstrip("/"))+"/proj-w"; os.makedirs(proj,exist_ok=True)
subprocess.run("git init -q; git -c user.name=b -c user.email=b@b commit -q --allow-empty -m x",shell=True,cwd=proj)
sp=str(uuid.uuid4()); call("Mutate",{"op":"createSpace","spaceId":sp,"deviceId":dev,"path":proj})
spaces=call("WatchSpaces",{},stream=1); sp=[x["id"] for x in spaces if x["path"]==proj][0]
CFG={"harness":"mock","model":"mock-1","reasoning":None,"sandbox":"danger-full-access","access":"full-access"}
def new_chat(title):
    c=str(uuid.uuid4()); call("Mutate",{"op":"createChat","chatId":c,"spaceId":sp,"config":CFG}); call("Mutate",{"op":"renameChat","chatId":c,"title":title}); return c
def run(c,prompt):
    call("QueueCommand",{"chatId":c,"command":{"kind":"run","messageId":str(uuid.uuid4()),"request":{"prompt":prompt,"model":None,"reasoning":None,"modelOptions":{},"cwd":proj,"sandbox":"danger-full-access","access":"full-access","autoApprove":False,"resume":None}}})
def stop(c): call("QueueCommand",{"chatId":c,"command":{"kind":"interrupt"}})
def watcher(c):
    e=dict(env); e["RPC_PROBE_TIMEOUT_SECS"]="3600"
    return subprocess.Popen([PROBE,f"ws://127.0.0.1:{port}","WatchDocMessages",json.dumps({"chatId":c}),"--stream"],env=e,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
short=new_chat("w short")
phase("idle, fresh engine, 1 chat",settle=60)
w=watcher(short); run(short,"stream"); phase("streaming, short chat, watched",settle=10); stop(short); w.kill()
long=new_chat("w long")
for n in range(8):
    run(long,f"seed{n}"); time.sleep(4)
phase("idle, after a long chat settled",settle=30)
w=watcher(long); run(long,"stream"); phase("streaming, long chat, watched",settle=10); stop(long); w.kill()
for i in range(300): new_chat(f"w {i}")
phase("idle, registry with 300 more chats",settle=60)
w=watcher(long); run(long,"stream"); phase("streaming, long chat, 300 more chats, watched",settle=10); stop(long); w.kill()
phase("idle again, after everything",settle=30)
