import sys;sys.path.insert(0,'.')
from lib import *
print(errs()[-600:])
k=uuid.uuid4().hex[:3]
mk('z-a'+k,'Alpha '+k); time.sleep(.8)
print(c('click',target=f'role:button "Alpha {k}"').get('error')); time.sleep(1.2)
print(tree('#chat-composer >> role:button "Model"',2,400))
print(c('click',target='#chat-composer >> role:button "Model"').get('error')); time.sleep(.7)
print(tree('role:dialog',6,2500)[:2600] if False else '')
t=c('tree',depth=99,budget=30000).get('text','')
i=t.find('model-picker-panel')
print(t[i-300:i+2200])
print(pop('t1'))
print(errs()[-800:])
