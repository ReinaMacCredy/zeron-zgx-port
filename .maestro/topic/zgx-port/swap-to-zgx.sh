#!/usr/bin/env bash
set -uo pipefail

NEW="${1:-/Users/reinamaccredy/Code/zeron-fork/target/package-zgx/Zeron.app}"
APP=/Applications/Zeron.app
ASIDE="/Applications/Zeron gpui 0.2.132.app"
FAILED_DIR="$HOME/.zeron-zgx-aside"
STAMP="${SWAP_STAMP:-$(date +%Y%m%d-%H%M%S)}"
LOG="$HOME/Library/Logs/zeron-swap-$STAMP.log"
LSREGISTER=/System/Library/Frameworks/CoreServices.framework/Frameworks/LaunchServices.framework/Support/lsregister

if [[ -z "${SWAP_DETACHED:-}" ]]; then
  mkdir -p "$HOME/Library/Logs"
  # The chat running this lives under the engine it stops, so the work moves to a session of its own first.
  SWAP_DETACHED=1 SWAP_STAMP="$STAMP" nohup /usr/bin/perl -MPOSIX -e 'POSIX::setsid(); exec @ARGV' /bin/bash "$0" "$@" >>"$LOG" 2>&1 </dev/null &
  echo "swap detached as pid $!; log: $LOG"
  exit 0
fi

unset ZERON_APP ZERON_DATA_DIR ZERON_EDGE_URL ZERON_IPC_PORT ZERON_MANAGED_ENGINE ZERON_ORIGIN ZERON_WORKOS_CLIENT_ID
STOPPED=
log() { echo "$(date '+%H:%M:%S') $*"; }
plist() { /usr/libexec/PlistBuddy -c "Print :$2" "$1/Contents/Info.plist" 2>/dev/null; }
die() {
  log "ABORT: $*"
  if [[ -n "$STOPPED" && -d "$APP" && -z "$(plist "$APP" ZeronInterface)" ]]; then
    log "reopening the gpui app"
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

log "swap to zgx: new bundle $NEW, log $LOG"

[[ -d "$NEW" ]] || die "no bundle at $NEW"
[[ "$(plist "$NEW" CFBundleIdentifier)" == sh.zeron.app ]] || die "$NEW is not sh.zeron.app"
[[ "$(plist "$NEW" ZeronInterface)" == zgx ]] || die "$NEW is not the zgx interface"
codesign --verify --strict "$NEW" || die "$NEW fails codesign --verify"
[[ -d "$APP" ]] || die "no $APP"
[[ -z "$(plist "$APP" ZeronInterface)" ]] || die "$APP is already the zgx interface"
[[ ! -e "$ASIDE" ]] || die "$ASIDE exists already"
[[ ! -e "$HOME/.zeron-backup-pre-zgx-$STAMP" ]] || die "backup target exists"
log "preflight ok: $(plist "$NEW" CFBundleShortVersionString) ($(plist "$NEW" CFBundleVersion)) replaces $(plist "$APP" CFBundleShortVersionString)"
log "running now: $(ps -axo pid=,comm= | grep -F "$APP/Contents/MacOS/" | tr '\n' ';')"

STOPPED=1
stop_exe "$APP/Contents/MacOS/zeron"
stop_exe "$APP/Contents/MacOS/Zeron Engine"
listener="$(lsof -nP -tiTCP:27654 -sTCP:LISTEN 2>/dev/null | tr '\n' ' ')"
[[ -z "${listener// /}" ]] || die "port 27654 still served by pid $listener; nothing moved"

log "backup: cp -cR ~/.zeron ~/.zeron-backup-pre-zgx-$STAMP"
cp -cR "$HOME/.zeron" "$HOME/.zeron-backup-pre-zgx-$STAMP" || die "backup failed; nothing moved"

log "mv $APP -> $ASIDE"
mv "$APP" "$ASIDE" || die "could not move $APP aside"
log "ditto $NEW -> $APP"
if ! ditto "$NEW" "$APP" || ! codesign --verify --strict "$APP"; then
  log "install failed: putting the gpui app back"
  if [[ -e "$APP" ]]; then
    mkdir -p "$FAILED_DIR"
    mv "$APP" "$FAILED_DIR/Zeron zgx failed $STAMP.app" && "$LSREGISTER" -u "$FAILED_DIR/Zeron zgx failed $STAMP.app"
  fi
  mv "$ASIDE" "$APP" || die "could not put $ASIDE back at $APP: do it by hand"
  die "install failed; gpui app restored"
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
log "app: $(pids_of "$APP/Contents/MacOS/zeron" | tr '\n' ' ')"
log "done. backup at ~/.zeron-backup-pre-zgx-$STAMP; rollback: bash /Users/reinamaccredy/Code/zeron-fork/.maestro/topic/zgx-port/rollback-to-gpui.sh"
