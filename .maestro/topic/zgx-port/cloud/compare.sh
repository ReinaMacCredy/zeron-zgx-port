#!/bin/bash
# compare.sh <ui.log> <host.log>: new reds against the Linux baseline
B=/home/user/zeron-zgx-port/.maestro/topic/zgx-port/cloud
grep -E '^FAIL ' "$1" | sed 's/^FAIL //' | sort > /tmp/cloud/cur-ui.reds
grep -E "^test .* FAILED" "$2" | grep -v "^test result" | sed 's/^test //;s/ \.\.\. FAILED//' | sort > /tmp/cloud/cur-host.reds
echo "UI: $(grep -E 'passed,' "$1" | tail -1)"
echo "UI new reds:"; comm -13 $B/base-ui.reds /tmp/cloud/cur-ui.reds
echo "UI fixed:"; comm -23 $B/base-ui.reds /tmp/cloud/cur-ui.reds
grep -E "^test result" "$2" | awk '{p+=$4; f+=$6} END{print "Host: "p" passed "f" failed"}'
echo "Host new reds:"; comm -13 $B/base-host.reds /tmp/cloud/cur-host.reds
echo "Host fixed:"; comm -23 $B/base-host.reds /tmp/cloud/cur-host.reds
