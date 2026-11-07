import sys;sys.path.insert(0,'.')
from lib import *
tag=sys.argv[1]
L=lambda i:{'kind':'leaf','id':i}
TREES='screens/shell/split.luau::inset_split_trees'
k=uuid.uuid4().hex[:3]
mk('z-key'+k,'Keys '+k); time.sleep(.6)
print(c('click',target=f'role:button "Keys {k}"').get('error')); time.sleep(1.5)
print(c('state')['data']['chat.session']['id'])
MSG='#chat-composer >> role:textbox "Message"'
print(tree(MSG,0,2)[:100])
def setdraft(n): c('set',name='chat.composer.text',value=('lorem ipsum '*(n//12+1))[:n]); time.sleep(.8)
out=[]
for n in (1,500,5000):
    setdraft(n); click(MSG); time.sleep(.5); r=[]
    def go():
        for i in range(12):
            t=time.time(); c('type',target=MSG,text='x'); r.append((time.time()-t)*1000); time.sleep(.15)
    s=f'load={os.getloadavg()[0]:.1f} '+bench(f'{tag}-type-{n}-{k}',go,.4)+f' | call ms p50/max {perc(r,.5):.1f}/{max(r):.1f}'; print(s,flush=True); out.append(s)
setdraft(0)
open(SP+f'keys-{tag}.txt','w').write('\n'.join(out))
