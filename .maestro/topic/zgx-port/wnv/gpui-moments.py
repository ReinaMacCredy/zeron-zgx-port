import sys,subprocess,re,os
Z='/Users/reinamaccredy/Code/zeron-fork/target/debug/zeron'; T='Zeron Dev 77'
R='/Users/reinamaccredy/Code/zeron-fork/.maestro/topic/zgx-port/shots/whats-new-visuals/raw/'
theme=sys.argv[1]; moments=[(float(t),id,name) for t,id,name in (a.split(':') for a in sys.argv[2:])]
def z(action,args='{}'): return subprocess.run([Z,'app',action,args,'--target',T],capture_output=True,text=True).stdout
z('key','{"keys":"escape"}'); z('clock','{"do":"advance","ms":300}')
z('set','{"theme":"%s"}'%theme)
z('click','{"select":"Button \\"Help\\""}'); z('clock','{"do":"advance","ms":400}')
z('click','{"x":120,"y":761}')
now=0.0
for t,id,name in sorted(moments):
    z('clock','{"do":"advance","ms":%d}'%round((t-now)*1000)); now=t
    subprocess.run(['./gpui-at.sh',name])
    print(id,t,name)
