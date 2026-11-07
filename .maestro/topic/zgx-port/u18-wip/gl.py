import sys,time,re,json,subprocess,os,uuid
ROOT='/Users/reinamaccredy/Code/zeron-fork/'
GD=ROOT+'target/macos-dev72'; GP=49872
_env={k:v for k,v in os.environ.items() if k not in ('ZERON_APP','ZERON_DATA_DIR','ZERON_EDGE_URL','ZERON_IPC_PORT','ZERON_MANAGED_ENGINE','ZERON_ORIGIN','ZERON_WORKOS_CLIENT_ID')}
def rpcg(m,p,D=GD,PORT=GP):
    e=dict(_env); e['ZERON_IPC_TOKEN_FILE']=D+'/data/ipc-token'; e['ZERON_IPC_TOKEN']=open(D+'/data/ipc-token').read().strip()
    o=subprocess.run([ROOT+'target/debug/examples/rpc_probe',f'ws://127.0.0.1:{PORT}',m,json.dumps(p)],capture_output=True,text=True,env=e)
    if o.returncode!=0: print('rpc',m,o.stderr.strip()[:300])
    try: return json.loads(o.stdout) if o.stdout.strip() else None
    except: return o.stdout
def g(a,**k):
    o=subprocess.run(['./g.sh',a,json.dumps(k)] if k else ['./g.sh',a],capture_output=True,text=True)
    return o.stdout
