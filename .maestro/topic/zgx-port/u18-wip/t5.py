import sys;sys.path.insert(0,'.')
from lib import *
def sess(): 
    s=c('state')['data'].get('chat.session') or {}
    return {k:s.get(k) for k in('id','harness','model','effort','fast')}
print(c('set',name='screens/chat/shared.luau::x',value=0).get('ok')) if False else None
t=tree('#shell-sidebar',3,3000)
print(t[:200])
k=uuid.uuid4().hex[:3]
cid='z-h'+k
mk(cid,'Hist '+k); time.sleep(.5); say(cid,'hello there'); time.sleep(4)
print(c('click',target=f'role:button "Hist {k}"').get('error')); time.sleep(1.5)
print(sess())
MODEL='#chat-composer >> role:button "Model"'
click(MODEL); time.sleep(.5)
click('#model-picker-title'); time.sleep(.4)
print(click('role:option "Fable 5"').get('error')); time.sleep(.6)
t=c('tree',depth=99,budget=30000).get('text','')
print('asked' , 'Switch model?' in t, ' option ' in t)
i=t.find('Switch model?'); print(t[max(0,i-200):i+900])
snap('t5-dialog-dark')
print(c('key',keys=['2'])); time.sleep(.6)
t=c('tree',depth=99,budget=30000).get('text','')
print('after 2: dialog', 'Switch model?' in t, 'picker open', ' option ' in t, sess())
print(errs()[-300:])
