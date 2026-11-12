#!/usr/bin/env python3
"""What the keep sheet records (preview::digest + approve), written into the keep lab's own HOME only.
The sheet is its own host, unreachable by the driver in a release build, so the lab stands in for the click."""
import hashlib, json, os, struct, sys
K="/Users/reinamaccredy/Code/zeron-fork/target/zgx-dev62/keep"
tid=sys.argv[1]
root=f"{K}/data/templates/{tid}"
files={}
for d,ds,fs in os.walk(root):
    ds[:]=[x for x in ds if not x.startswith('.')]
    for f in fs:
        rel=os.path.relpath(os.path.join(d,f),root)
        if f.startswith('.') or rel in("zeron-template.json","preview.png","README.md"): continue
        files[rel]=os.path.join(d,f)
h=hashlib.sha256()
for rel in sorted(files):
    b=open(files[rel],'rb').read(); r=rel.encode()
    h.update(struct.pack('<Q',len(r))); h.update(r); h.update(struct.pack('<Q',len(b))); h.update(b)
dig=h.hexdigest()
p=f"{K}/home/Library/Application Support/zeron-zgx/template-trust/approvals.json"
os.makedirs(os.path.dirname(p),exist_ok=True)
json.dump({tid:dig},open(p,"w"),indent=2)
print(tid,dig,len(files))
os.utime(f"{root}/zeron-template.json")
