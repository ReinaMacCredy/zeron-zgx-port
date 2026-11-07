---
name: zeron-cua-driver-standalone-bench
description: "How to A/B a vendored cua-driver build from the shell without a Dev bundle (TCC, sessions, script traps); overlay + capture CPU fix merged 361c30d8 2026-10-16"
metadata:
  node_type: memory
  type: project
  originSessionId: 04c7b461-0db3-47cb-8980-7ee89137a0c6
  modified: 2026-10-16T13:03:20.835Z
---

cua-driver CPU fix merged to local main 361c30d8 on 2026-10-16 (not pushed): the overlay paints each cursor into a cursor-sized sublayer (`paint_extent` in cursor-overlay) instead of a fullscreen pixmap; `get_window_state` asks ScreenCaptureKit for the max_dimension fit (`screenshot_window_fitted`). Driver CPU while gliding 87% -> 9%; per observation ~480 -> ~30 ms. Bench scripts: `.maestro/topic/cpu-disk-audit/bench/` (overlay-bench.sh, overlay-shot.sh, cap-bench.sh).

Standalone driver from the shell, no Dev bundle:
- `CUA_DRIVER_RS_RESPONSIBILITY_DISCLAIMED=1` skips the re-exec disclaim, so the driver inherits the shell's TCC grants (Screen Recording works). Add `--no-permissions-gate`; `--embedded` refuses without the authenticated host.
- Each `cua-driver call` is a one-shot session whose end removes the cursor; pass `"session":"x"` on every call.
- Never bare `wait` in a script that backgrounds `serve`; it waits for the server forever. Wait on the specific pid.
- Shadow `screencapture` in PATH with a script that touches a marker to prove the SCK path never fell back.
- `max_dimension` is clamped to >=1 (0 gives a 1x1 shot); omit it for the default ceiling (1568).
- `screencapture -l <overlay wid>` captures just the transparent overlay window for pixel diffs.

Dev bundles that set `ZERON_IPC_PORT=27654` show production chats, so their "idle" CPU includes production spinners. See [[zeron-fork-disk-hygiene]], [[zeron-app-perf]].
