import sys;sys.path.insert(0,'.')
from lib import *
def sess(): 
    s=c('state')['data'].get('chat.session') or {}
    return {k:s.get(k) for k in('harness','model','effort','fast','options')}
c('key',keys=['Escape']) ; time.sleep(.3)
print('after esc list', ' option ' in c('tree',depth=99,budget=30000).get('text',''), ' dialog ' in c('tree',depth=99,budget=30000).get('text',''))
c('click',target='#model-picker-title'); time.sleep(.4)
print(c('click',target='role:option "Opus 5.5"').get('error')); time.sleep(.6)
print('picked',sess())
print(tree('#chat-composer >> role:button "Model"',2,300))
print(pop('t4opus')[-1])
t=c('tree',depth=99,budget=30000).get('text','')
i=t.find('model-picker-panel'); print(t[i-40:i+1700])
print(errs()[-300:])
c('mark',name='s0'); time.sleep(5); print(z('frames','{"since":"s0","summary":true}')[:200])
for k in ['ArrowLeft','ArrowLeft','End','Home','ArrowRight','ArrowRight','ArrowRight']:
    c('key',keys=[k]); time.sleep(.25)
print('keys',sess())
c('key',keys=['f']); time.sleep(.5); print('fast',sess())
print(pop('t4fast')[-1])
print(tree('#chat-composer >> role:button "Model"',3,400))
c('mark',name='s1'); time.sleep(5); print(z('frames','{"since":"s1","summary":true}')[:200])
c('key',keys=['f']); time.sleep(.5)
c('key',keys=['Tab']); time.sleep(.6)
print('tab', ' option ' in c('tree',depth=99,budget=30000).get('text',''))
print(pop('t4tab')[-1])
c('key',keys=['Tab']); time.sleep(.4); print(pop('t4tab2')[-1])
print(errs()[-300:])
