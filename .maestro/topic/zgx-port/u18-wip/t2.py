import sys;sys.path.insert(0,'.')
from lib import *
def shot(name):
    return [p for p in pop(name)]
key('return') if False else None
print(c('click',target='#model-picker-title').get('error')); time.sleep(.6)
t=c('tree',depth=99,budget=30000).get('text','')
i=t.find(' dialog '); print(t[i-20:i+1500])
print(shot('t2list')); print(errs()[-500:])
print(c('type',text='son').get('error')); time.sleep(.4)
print(shot('t2search'))
t=c('tree',depth=99,budget=30000).get('text','')
for l in t.split('\n'):
    if ' option ' in l: print(l[:100])
