import sys
from PIL import Image, ImageDraw
R='/Users/reinamaccredy/Code/zeron-fork/.maestro/topic/zgx-port/shots/whats-new-visuals/raw/'
BOX={'answer-pill':(0,(530,352,972,528)),'keep-awake':(1,(530,320,972,496)),'compaction-morph':(2,(542,595,972,703)),'swipe-dot':(3,(542,352,972,460)),'tab-drag':(3,(542,594,972,702))}
def gpui(label,id):
    s,b=BOX[id]; return Image.open(f'{R}gpui-{label}-s{s}.png').convert('RGB').crop(b)
def zgx(label,id):
    im=Image.open(f'{R}zgx-{label}-{id}.png').convert('RGB'); return im.resize((im.width//2,im.height//2),Image.LANCZOS)
def pair(rows,out):
    # rows: list of (title, gpui img, zgx img)
    W=max(g.width for _,g,_ in rows)+max(z.width for _,_,z in rows)+30
    H=sum(max(g.height,z.height)+24 for _,g,z in rows)
    o=Image.new('RGB',(W,H),(128,128,128)); d=ImageDraw.Draw(o); y=0
    gw=max(g.width for _,g,_ in rows)
    for t,g,z in rows:
        d.text((4,y+4),f'{t}   gpui (left) | zgx (right)',fill=(255,255,255)); y+=20
        o.paste(g,(0,y)); o.paste(z,(gw+20,y)); y+=max(g.height,z.height)+4
    o.save(out)
if __name__=='__main__':
    theme=sys.argv[1]; zl=sys.argv[2]; out=sys.argv[3]
    gl={'answer-pill':f'{theme}-t1400','keep-awake':f'{theme}-t1800','compaction-morph':f'{theme}-t4200','swipe-dot':f'{theme}-t1800','tab-drag':f'{theme}-t1800'}
    pair([(id,gpui(gl[id],id),zgx(zl,id)) for id in BOX],out)
