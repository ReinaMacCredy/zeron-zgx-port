#!/bin/bash
# compare.sh <ui.log> <host.log>: new reds against the Linux baseline; a new UI red
# that failed on "script exceeded its time budget" is rerun alone and counts only if it fails again.
B=/home/user/zeron-zgx-port/.maestro/topic/zgx-port/cloud
grep -E '^FAIL ' "$1" | sed 's/^FAIL //' | sort > /tmp/cloud/cur-ui.reds
grep -E "^test .* FAILED" "$2" | grep -v "^test result" | sed 's/^test //;s/ \.\.\. FAILED//' | sort > /tmp/cloud/cur-host.reds
echo "UI: $(grep -E 'passed,' "$1" | tail -1)"
echo "UI new reds:"
comm -13 $B/base-ui.reds /tmp/cloud/cur-ui.reds | while read -r t; do
  if grep -A1 -F "FAIL $t" "$1" | grep -q "time budget"; then
    name="${t% (ui/tests/*}"
    r=$(cd /home/user/zeron-zgx-port/apps/zgx && /opt/zgxcli/bin/zgx test ui "$name" 2>&1 | grep -E "passed,")
    case "$r" in *" 0 failed"*) echo "  flake (time budget, passed alone): $t";; *) echo "  RED: $t ($r)";; esac
  else echo "  RED: $t"; fi
done
echo "UI fixed:"; comm -23 $B/base-ui.reds /tmp/cloud/cur-ui.reds | sed 's/^/  /'
grep -E "^test result" "$2" | awk '{p+=$4; f+=$6} END{print "Host: "p" passed "f" failed"}'
echo "Host new reds:"; comm -13 $B/base-host.reds /tmp/cloud/cur-host.reds | sed 's/^/  RED: /'
echo "Host fixed:"; comm -23 $B/base-host.reds /tmp/cloud/cur-host.reds | sed 's/^/  /'
