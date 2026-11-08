#!/bin/bash
S=/private/tmp/claude-501/-Users-reinamaccredy-Code-zeron-fork/e1e8f0cb-9248-4500-9fd3-98322f7a1570/scratchpad
unset ZERON_APP ZERON_DATA_DIR ZERON_EDGE_URL ZERON_IPC_PORT ZERON_MANAGED_ENGINE ZERON_ORIGIN ZERON_WORKOS_CLIENT_ID
cd $S/u18/tree && $S/zgx-cli/bin/zgx test ui > $S/u18/full.log 2>&1
rg '^FAIL|passed,' $S/u18/full.log | cut -c1-150
