#!/usr/bin/env bash
# usage: seed_computer.sh <engine-bin> <root> <port> ; starts a mock engine, runs the scripted computer turn, leaves it running
. /Users/reinamaccredy/Code/zeron-fork/.maestro/topic/zgx-port/u8/lab/env.sh
BIN=$1; ROOT=$2; PORT=$3; D=$ROOT/data; mkdir -p "$D" "$ROOT/home"
HERE=$REPO/.maestro/topic/zgx-port/u8/lab
(clean HOME="$ROOT/home" CLAUDE_CONFIG_DIR="$ROOT/home/.claude" CODEX_HOME="$ROOT/home/.codex" ZERON_DATA_DIR="$D" ZERON_IPC_PORT=$PORT ZERON_EDGE_URL=http://127.0.0.1:9 ZERON_HARNESS=mock ZERON_MOCK_DELAY_MS=20 ZERON_MOCK_SCRIPT="$HERE/mock-computer.json" nohup "$BIN" > "$ROOT/engine.log" 2>&1 &)
for i in $(seq 1 60); do nc -z 127.0.0.1 $PORT 2>/dev/null && break; sleep 1; done
DEV=$(probe $PORT "$D" LocalDevice '{}' | python3 -c "import json,sys;d=json.load(sys.stdin);print(d.get('deviceId') or d.get('id'))")
P=$ROOT/proj; mkdir -p "$P"; (cd "$P"; git init -q; git -c user.name=b -c user.email=b@b commit -q --allow-empty -m x)
probe $PORT "$D" Mutate "{\"op\":\"createSpace\",\"spaceId\":\"b8000000-0000-4000-8000-000000000001\",\"deviceId\":\"$DEV\",\"path\":\"$P\"}" >/dev/null
SP=$(RPC_PROBE_TIMEOUT_SECS=5 probe $PORT "$D" WatchSpaces '{}' --stream 1 | python3 -c "import json,sys;print([x['id'] for x in json.load(sys.stdin) if x['path']=='$P'][0])")
C=b8000000-0000-4000-8000-00000000000a
probe $PORT "$D" Mutate "{\"op\":\"createChat\",\"chatId\":\"$C\",\"spaceId\":\"$SP\",\"config\":{\"harness\":\"mock\",\"model\":\"mock-1\",\"reasoning\":null,\"sandbox\":\"danger-full-access\",\"access\":\"full-access\"}}" >/dev/null
probe $PORT "$D" Mutate "{\"op\":\"renameChat\",\"chatId\":\"$C\",\"title\":\"u8 computer\"}" >/dev/null
probe $PORT "$D" QueueCommand "{\"chatId\":\"$C\",\"command\":{\"kind\":\"run\",\"messageId\":\"$(uuidgen | tr A-Z a-z)\",\"request\":{\"prompt\":\"go\",\"model\":null,\"reasoning\":null,\"modelOptions\":{},\"cwd\":\"$P\",\"sandbox\":\"danger-full-access\",\"access\":\"full-access\",\"autoApprove\":false,\"resume\":null}}}"
sleep 3
RPC_PROBE_TIMEOUT_SECS=5 probe $PORT "$D" WatchDocMessages "{\"chatId\":\"$C\"}" --stream 1 > "$ROOT/doc-frame.json"
python3 - "$ROOT/doc-frame.json" <<'PY'
import json,sys,re
t=open(sys.argv[1]).read()
print("frame bytes",len(t)); print("secrets in decoded doc:",sorted(set(re.findall(r'U8SECRET-[a-z]+',t))))
d=json.loads(t)
entries=d.get('reset') or d.get('entries') or []
for e in entries:
    for p in e.get('parts',[]):
        if p.get('kind')=='tool': print(json.dumps({'id':p['id'],'call':p.get('call'),'output':p.get('output')})[:400])
PY
