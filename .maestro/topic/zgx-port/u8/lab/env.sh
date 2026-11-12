# source me: clean env helpers for U8 labs; never reach port 27654 or ~/.zeron
REPO=/Users/reinamaccredy/Code/zeron-fork
LAB=$REPO/target/u8-lab
BASE=$REPO/target/u8-base
Z=$REPO/target/debug/zeron
clean() { env -u ZERON_APP -u ZERON_DATA_DIR -u ZERON_EDGE_URL -u ZERON_IPC_PORT -u ZERON_MANAGED_ENGINE -u ZERON_ORIGIN -u ZERON_WORKOS_CLIENT_ID -u ZERON_PROJECT_ROOT -u ZERON_IPC_TOKEN -u ZERON_IPC_TOKEN_FILE -u ZERON_RUN_SECRET "$@"; }
probe() { # probe <port> <data> <method> <json> [--stream n]
  local port=$1 data=$2; shift 2
  clean ZERON_DATA_DIR="$data" "$BASE/rpc_probe" "ws://127.0.0.1:$port" "$@"
}
