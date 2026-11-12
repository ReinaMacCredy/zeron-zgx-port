#!/usr/bin/env bash
set -uo pipefail

APP=/Applications/Zeron.app
GPUI="/Applications/Zeron gpui 0.2.132.app"
STAMP="${SWAP_STAMP:-$(date +%Y%m%d-%H%M%S)}"
ZGX_ASIDE="$HOME/.zeron-zgx-aside/Zeron zgx $STAMP.app"
LOG="$HOME/Library/Logs/zeron-rollback-$STAMP.log"
LSREGISTER=/System/Library/Frameworks/CoreServices.framework/Frameworks/LaunchServices.framework/Support/lsregister
RESTORE_HINT="Data is not restored: ~/.zeron keeps what the zgx app wrote. To go back to the pre-swap data, quit Zeron and its engine, then: mv ~/.zeron ~/.zeron-after-zgx && cp -cR ~/.zeron-backup-pre-zgx-<stamp> ~/.zeron && open /Applications/Zeron.app"

if [[ -z "${SWAP_DETACHED:-}" ]]; then
  mkdir -p "$HOME/Library/Logs"
  # The chat running this lives under the engine it stops, so the work moves to a session of its own first.
  SWAP_DETACHED=1 SWAP_STAMP="$STAMP" nohup /usr/bin/perl -MPOSIX -e 'POSIX::setsid(); exec @ARGV' /bin/bash "$0" "$@" >>"$LOG" 2>&1 </dev/null &
  echo "rollback detached as pid $!; log: $LOG"
  echo "$RESTORE_HINT"
  exit 0
fi

unset ZERON_APP ZERON_DATA_DIR ZERON_EDGE_URL ZERON_IPC_PORT ZERON_MANAGED_ENGINE ZERON_ORIGIN ZERON_WORKOS_CLIENT_ID
STOPPED=
log() { echo "$(date '+%H:%M:%S') $*"; }
plist() { /usr/libexec/PlistBuddy -c "Print :$2" "$1/Contents/Info.plist" 2>/dev/null; }
die() {
  log "ABORT: $*"
  if [[ -n "$STOPPED" && -d "$APP" ]]; then
    log "reopening $APP"
    open "$APP" || log "open $APP failed: open it by hand"
  fi
  exit 1
}

pids_of() {
  ps -axo pid=,comm= | awk -v exe="$1" '{ pid=$1; sub(/^ *[0-9]+ /, ""); if ($0 == exe) print pid }'
}

stop_exe() {
  local exe="$1" pids waited
  pids="$(pids_of "$exe" | tr '\n' ' ')"
  [[ -n "${pids// /}" ]] || { log "not running: $exe"; return 0; }
  log "TERM $pids ($exe)"
  kill -TERM $pids 2>/dev/null
  for waited in $(seq 1 15); do
    sleep 1
    [[ -z "$(pids_of "$exe")" ]] && { log "exited after ${waited}s: $exe"; return 0; }
  done
  pids="$(pids_of "$exe" | tr '\n' ' ')"
  log "KILL $pids ($exe)"
  kill -KILL $pids 2>/dev/null
  sleep 1
  [[ -z "$(pids_of "$exe")" ]] || die "still running after KILL: $exe"
}

log "rollback to gpui, log $LOG"

[[ -d "$GPUI" ]] || die "no gpui bundle at $GPUI"
[[ -z "$(plist "$GPUI" ZeronInterface)" ]] || die "$GPUI is not the gpui app"
codesign --verify --strict "$GPUI" || die "$GPUI fails codesign --verify"
[[ -d "$APP" ]] || die "no $APP"
[[ "$(plist "$APP" ZeronInterface)" == zgx ]] || die "$APP is not the zgx app; nothing to roll back"
[[ ! -e "$ZGX_ASIDE" ]] || die "$ZGX_ASIDE exists already"
log "running now: $(ps -axo pid=,comm= | grep -F "$APP/Contents/MacOS/" | tr '\n' ';')"

STOPPED=1
stop_exe "$APP/Contents/MacOS/zeron"
stop_exe "$APP/Contents/MacOS/Zeron Engine"
listener="$(lsof -nP -tiTCP:27654 -sTCP:LISTEN 2>/dev/null | tr '\n' ' ')"
[[ -z "${listener// /}" ]] || die "port 27654 still served by pid $listener; nothing moved"

log "mv $APP -> $ZGX_ASIDE"
mkdir -p "$(dirname "$ZGX_ASIDE")"
mv "$APP" "$ZGX_ASIDE" || die "could not move $APP aside"
# Its 0.2.132.9999 would outrank the gpui app's 0.2.132 for zeron:// and the bundle id.
"$LSREGISTER" -u "$ZGX_ASIDE"
log "mv $GPUI -> $APP"
if ! mv "$GPUI" "$APP"; then
  mv "$ZGX_ASIDE" "$APP" || die "could not put back the gpui app nor the zgx app ($ZGX_ASIDE)"
  die "could not put the gpui app back; zgx app restored"
fi

log "open $APP"
open "$APP" || log "open $APP failed: open it by hand"
for waited in $(seq 1 60); do
  sleep 1
  listener="$(lsof -nP -tiTCP:27654 -sTCP:LISTEN 2>/dev/null | head -1)"
  [[ -n "$listener" ]] && break
done
if [[ -n "$listener" ]]; then
  log "engine on 27654: pid $listener, $(ps -o comm= -p "$listener")"
else
  log "no engine on 27654 after 60s; check the app"
fi
log "done. zgx bundle kept at $ZGX_ASIDE"
log "$RESTORE_HINT"
