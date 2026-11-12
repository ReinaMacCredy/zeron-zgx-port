import os,re,sys
sys.path.insert(0,os.path.dirname(__file__))
from pair import *
OUT='/Users/reinamaccredy/Code/zeron-fork/.maestro/topic/zgx-port/shots/whats-new-visuals/'
REST={'answer-pill':'t1400','keep-awake':'t1800','compaction-morph':'t4200','swipe-dot':'t1800','tab-drag':'t1800'}
def half(path):
    im=Image.open(path).convert('RGB'); return im.resize((im.width//2,im.height//2),Image.LANCZOS)
rows={'dark':[],'light':[]}
for theme in ('dark','light'):
    g=Image.open(f'{R}gpui-{theme}-rest-card-win.png').convert('RGB').crop((50,655,300,895))
    rows[theme].append(('answer-pill-hero card, rest t=1.4',g,half(f'{R}zgx-{theme}-rest-card.png')))
    for id,gl in REST.items():
        rows[theme].append((f'{id}, rest',gpui(f'{theme}-{gl}',id),zgx(f'{theme}-rest',id)))
    for f in sorted(os.listdir(R)):
        m=re.match(rf'zgx-{theme}-(.*)-m(\d+).png$',f)
        if not m: continue
        id,t=m[1],m[2]
        gl=f'{theme}-{id}-{t}' if not (theme=='light' and id=='keep-awake' and t=='53') else 'light-keep-awake-53'
        rows[theme].append((f'{id}, t={int(t)/1000}' + (' (gpui one period on)' if gl=='light-keep-awake-53' else ''),gpui(gl,id),half(R+f)))
for theme in rows:
    for title,g,z in rows[theme]:
        name=title.split(',')[0]+'-'+theme+'-'+('rest' if 'rest' in title else 't'+title.split('t=')[1].split(' ')[0])
        pair([(title+' ['+theme+']',g,z)],OUT+name+'.png')
    pair([(t+' ['+theme+']',g,z) for t,g,z in rows[theme]],OUT+f'contact-sheet-{theme}.png')
print(sorted(f for f in os.listdir(OUT) if f.endswith('.png')))
