import sys,time,re,json,subprocess,os,socket,glob,uuid
SH='/Users/reinamaccredy/Code/zeron-fork/.maestro/topic/zgx-port/shots/'
SP='/private/tmp/claude-501/-Users-reinamaccredy-Code-zeron-fork/e1e8f0cb-9248-4500-9fd3-98322f7a1570/scratchpad/u18/'
ROOT='/Users/reinamaccredy/Code/zeron-fork/'
D=ROOT+'target/zgx-dev64'
PORT=49864
def _sock():
    for f in glob.glob('/Users/reinamaccredy/.zeron/run/ui-*.json'):
        try: d=json.load(open(f))
        except: continue
        if d.get('label')=='Zeron Beta Dev 64':
            try:
                os.kill(d['pid'],0); return d['socket']
            except OSError: pass
    raise Exception('no dev 64')
SOCK=None
def c(cmd,**f):
    global SOCK
    if not SOCK: SOCK=_sock()
    s=socket.socket(socket.AF_UNIX); s.settimeout(120); s.connect(SOCK)
    f['cmd']=cmd
    s.sendall((json.dumps(f)+'\n').encode())
    b=b''
    while not b.endswith(b'\n'):
        x=s.recv(1<<16)
        if not x: break
        b+=x
    return json.loads(b)
def st(n,v):
    r=c('set',name=n,value=v)
    if not r.get('ok'): print('ERR set',n,r)
def z(*a):
    return subprocess.run([SP+'z.sh',*a],capture_output=True,text=True).stdout
def snap(name):
    p=name if name.startswith('/') else SH+'u18-'+name+'.png'
    z('snapshot','--path',p); return p
def tree(sel=None,depth=0,budget=4000):
    k=dict(depth=depth,budget=budget)
    if sel: k['target']=sel
    return c('tree',**k).get('text','')
def click(t): return c('click',target=t)
def hover(t): return c('hover',target=t)
def key(*k): return c('key',keys=list(k))
def typ(t,target=None):
    k=dict(text=t)
    if target: k['target']=target
    return c('type',**k)
def geom(t):
    r=c('tree',target=t,depth=0,budget=4).get('text','').split('\n')[0]; return r[:110]
def bounds(t):
    m=re.search(r'(-?[\d.]+),(-?[\d.]+) (-?[\d.]+)x(-?[\d.]+)',geom(t))
    return tuple(float(x) for x in m.groups()) if m else None
def perc(v,p):
    v=sorted(v); return v[min(len(v)-1,int(len(v)*p))] if v else 0
def bench(name,during,wait=1.0):
    c('mark',name=name); during(); time.sleep(wait)
    j=z('frames','{"since":"%s","json":true}'%name)
    try: d=json.loads(j)
    except Exception as e: return name+' nojson '+j[:300]
    fs=d if isinstance(d,list) else d.get('frames',d)
    if not isinstance(fs,list): return name+' '+j[:300]
    def ph(f,k):
        for x in f.get('phases',[]):
            if x.get('phase')==k: return x.get('micros',0)
        return 0
    sc=[ph(f,'script') for f in fs]; la=[f.get('layout',{}).get('micros',0) for f in fs]; wk=[f.get('frame_micros',0) for f in fs]
    return f"{name}: frames={len(fs)} script p50/p90/total {perc(sc,.5)}/{perc(sc,.9)}/{sum(sc)} us, layout p50/p90/total {perc(la,.5)}/{perc(la,.9)}/{sum(la)} us, frame p50/p95/max {perc(wk,.5)}/{perc(wk,.95)}/{max(wk) if wk else 0} us"
_env={k:v for k,v in os.environ.items() if k not in ('ZERON_APP','ZERON_DATA_DIR','ZERON_EDGE_URL','ZERON_IPC_PORT','ZERON_MANAGED_ENGINE','ZERON_ORIGIN','ZERON_WORKOS_CLIENT_ID')}
def rpc(m,p):
    e=dict(_env); e['ZERON_IPC_TOKEN_FILE']=D+'/data/ipc-token'; e['ZERON_IPC_TOKEN']=open(D+'/data/ipc-token').read().strip()
    o=subprocess.run([ROOT+'target/debug/examples/rpc_probe',f'ws://127.0.0.1:{PORT}',m,json.dumps(p)],capture_output=True,text=True,env=e)
    if o.returncode!=0: print('rpc',m,o.stderr.strip()[:300])
    try: return json.loads(o.stdout) if o.stdout.strip() else None
    except: return o.stdout
def run(cid,prompt):
    return rpc('QueueCommand',{"chatId":cid,"command":{"kind":"run","messageId":str(uuid.uuid4()),"request":{"prompt":prompt,"cwd":D+'/home/work/sc',"sandbox":"workspace-write","autoApprove":True,"attachments":[],"harness":"mock","model":None,"reasoning":None,"resume":None,"worktree":None,"branch":None,"modelOptions":{}}}})
def stop(cid): return rpc('QueueCommand',{"chatId":cid,"command":{"kind":"interrupt"}})
def theme(x): st('screens/onboarding/state.luau::appearance',x); time.sleep(.6)
A='screens/shell/appearance.luau::'
_snap0=snap
def snap(name):
    p=_snap0(name)
    try:
        w=c('windows')['data'][0]['popups']
    except Exception: w=[]
    if w:
        from PIL import Image
        base=Image.open(p).convert('RGBA')
        sc=base.width/ c('windows')['data'][0]['width']
        for pop in w:
            m=re.match(r'@(\d+) (-?\d+),(-?\d+) (\d+)x(\d+)',pop)
            r=c('snapshot',target='@'+m.group(1))
            pth=(r.get('data') or {}).get('path')
            if pth:
                im=Image.open(pth).convert('RGBA')
                base.alpha_composite(im,(int(int(m.group(2))*sc),int(int(m.group(3))*sc)))
        base.convert('RGB').save(p)
    return p

CFG={"harness":"mock","model":None,"reasoning":None,"sandbox":"workspace-write","autoApprove":True,"modelOptions":{}}
WORK=D+'/home/work/sc'
def mk(cid,title=None,model=None,parent=None,space="sc",harness="mock"):
    cfg=dict(CFG); cfg["model"]=model; cfg["harness"]=harness
    p={"op":"createChat","chatId":cid,"config":cfg,"cwd":WORK}
    if space: p["spaceId"]=space
    if parent: p["createdByChatId"]=parent
    r=rpc('Mutate',p)
    if title: rpc('Mutate',{"op":"renameChat","chatId":cid,"title":title})
    return r
def say(cid,prompt):
    return rpc('QueueCommand',{"chatId":cid,"command":{"kind":"run","messageId":str(uuid.uuid4()),"request":{"prompt":prompt,"cwd":WORK,"sandbox":"workspace-write","autoApprove":True,"attachments":[],"harness":"mock","model":None,"reasoning":None,"resume":None,"worktree":None,"branch":None,"modelOptions":{}}}})
def ok(): return bash('errors')
def bash(*a): return z(*a)
def view(cid):
    click(f'#session-tab-{cid}') if False else None
    c('command',name='x') if False else None

def pop(prefix):
    import glob as g
    for f in g.glob('/Users/reinamaccredy/.zeron/run/ui-*.json'):
        d=json.load(open(f))
        if d.get('label')=='Zeron Beta Dev 64': pid=d['pid']
    subprocess.run(['/private/tmp/claude-501/-Users-reinamaccredy-Code-zeron-fork/e1e8f0cb-9248-4500-9fd3-98322f7a1570/scratchpad/u15lead/popcap',str(pid),SH+'u18-'+prefix])
    return sorted(g.glob(SH+'u18-'+prefix+'-*.png'))
def errs(): return '\n'.join(l[:260] for l in z('errors').split('\n') if 'boundary.luau:155' not in l and 'init.luau:656' not in l and l.strip())
