#!/usr/bin/env bash
# usage: seed.sh <N> <harness> <model> <server-file-prefix or ->
set -euo pipefail
N=$1; HARNESS=$2; MODEL=$3; FILE=${4:--}
REPO=/Users/reinamaccredy/Code/zeron-fork
R=$REPO/target/debug/examples/rpc_probe; W=ws://127.0.0.1:$((49800+N)); ROOT=$5
export ZERON_DATA_DIR=$ROOT/data
for i in $(seq 1 60); do nc -z 127.0.0.1 $((49800+N)) && break; sleep 1; done
D=$($R $W LocalDevice '{}'); DEV=$(echo "$D" | python3 -c "import json,sys;d=json.load(sys.stdin);print(d.get('deviceId') or d.get('id'))")
P=$ROOT/proj-u5; mkdir -p "$P"; (cd "$P"; git init -q; git -c user.name=b -c user.email=b@b commit -q --allow-empty -m x)
$R $W Mutate "{\"op\":\"createSpace\",\"spaceId\":\"b5000000-0000-4000-8000-000000000001\",\"deviceId\":\"$DEV\",\"path\":\"$P\"}" >/dev/null
SP=$($R $W WatchSpaces '{}' --stream 1 | python3 -c "import json,sys;print([x['id'] for x in json.load(sys.stdin) if x['path']=='$P'][0])")
for c in full:full-access:danger-full-access ask:supervised:workspace-write; do
  IFS=: read -r id access sb <<<"$c"; [ "$id" = full ] && idn=a || idn=b
  $R $W Mutate "{\"op\":\"createChat\",\"chatId\":\"b5000000-0000-4000-8000-00000000000${idn}\",\"spaceId\":\"$SP\",\"config\":{\"harness\":\"$HARNESS\",\"model\":\"$MODEL\",\"reasoning\":null,\"sandbox\":\"$sb\",\"access\":\"$access\"}}" >/dev/null
  $R $W Mutate "{\"op\":\"renameChat\",\"chatId\":\"b5000000-0000-4000-8000-00000000000${idn}\",\"title\":\"u5 $id\"}" >/dev/null
  if [ "$FILE" != "-" ]; then
    $R $W QueueCommand "{\"chatId\":\"b5000000-0000-4000-8000-00000000000${idn}\",\"command\":{\"kind\":\"run\",\"messageId\":\"$(uuidgen | tr A-Z a-z)\",\"request\":{\"prompt\":\"hold\",\"model\":null,\"reasoning\":null,\"modelOptions\":{},\"cwd\":\"$P\",\"sandbox\":\"$sb\",\"access\":\"$access\",\"autoApprove\":false,\"resume\":null}}}" >/dev/null
    for i in $(seq 1 20); do [ -f "$FILE.json" ] && break; sleep 1; done
    mv "$FILE.json" "$FILE-$id.json"
  fi
done
