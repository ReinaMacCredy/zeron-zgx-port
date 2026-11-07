import subprocess,json,time,re,sys
SH='/Users/reinamaccredy/Code/zeron-fork/.maestro/topic/zgx-port/shots/'
def run(*a): return subprocess.run(['./g.sh',*a],capture_output=True,text=True).stdout
def tree(): return run('tree')
def clk(select): return run('click',json.dumps({"select":select}))[:200]
def ref(text):
    for l in tree().split('\n'):
        if text in l:
            m=re.search(r'(e\d+) ',l)
            if m: return m.group(1),l
    return None,None
def click(text):
    r,l=ref(text)
    if not r: print('no',text); return
    print(run('click',json.dumps({"ref":r}))[:120].strip())
def key(k): return run('key',json.dumps({"keys":k}))[:120]
def snap(name,rect=None):
    a={"path":SH+'u18-g-'+name+'.png'}
    if rect: a['rect']=rect
    return run('snapshot',json.dumps(a))[:200]
