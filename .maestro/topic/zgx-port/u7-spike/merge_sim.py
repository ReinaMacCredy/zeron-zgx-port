#!/usr/bin/env python3
"""A fork hunk (3 inserted lines) placed in the base copy at every Nth line, 3-way merged against upstream's tip.
Reads git objects, writes only to the scratch dir given. Not a substitute for a real merge: it counts hunk collisions."""
import subprocess, sys, os
BASE, TIP = "205af5e86", "origin/zeron/zgx"
SCRATCH = sys.argv[1]
ROOT = "/Users/reinamaccredy/Code/zeron-fork"
def show(rev, p):
    r = subprocess.run(["git","show",f"{rev}:{p}"],cwd=ROOT,capture_output=True,text=True)
    return r.stdout if r.returncode==0 else None
os.makedirs(SCRATCH,exist_ok=True)
print(f"{'file':38} {'base':>5} {'tip':>5} {'tried':>5} {'clean':>5} {'conflict':>8}")
for f in sys.argv[2:]:
    p = "apps/zgx/ui/"+f
    b, t = show(BASE,p), show(TIP,p)
    if b is None:
        print(f"{f:38} new in window: nothing to merge against"); continue
    lines = b.splitlines(True)
    step = max(1,len(lines)//60)
    clean = bad = 0
    for at in range(step,len(lines),step):
        mine = lines[:at]+["-- fork a\n","-- fork b\n","-- fork c\n"]+lines[at:]
        for n,c in (("m",mine),("b",lines),("t",[t])):
            open(f"{SCRATCH}/{n}","w").write("".join(c))
        r = subprocess.run(["git","merge-file","-p",f"{SCRATCH}/m",f"{SCRATCH}/b",f"{SCRATCH}/t"],capture_output=True,text=True)
        if r.returncode==0: clean+=1
        else: bad+=1
    print(f"{f:38} {len(lines):5} {len(t.splitlines()):5} {clean+bad:5} {clean:5} {bad:8}")
