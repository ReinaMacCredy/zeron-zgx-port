# U15 working notes (survive compaction)

Base 97f5474f5. Scratch: $S/u15 ($S = session scratchpad): lib.py (driver), z.sh, launch64.sh, bench_composer.py, paste1mb.py, seed1000.py, bench-base-keep.txt.
Digests: u15/gpui-attachments.md, gpui-controls.md, gpui-menus-queue.md. PR diffs: $S/u15/pr1150.diff pr1237 pr1185 pr1250.

Driver facts:
- `key x` sends KeyDown/KeyUp only, no Text; `type` needs a target and clicks it first. cmd-v by driver does not run desktop clipboard_key.
- desktop key flow (zgx-desktop application.rs ~5025): KeyDown dispatch; not prevented -> clipboard_key; not prevented and no ctrl/meta -> InputEvent::Text to the focused editor.
- So type to focus: focus composer synchronously in root on_key, return false; Text lands in the composer. Fork change wanted: `type` without target = KeyDown, Text unless prevented, KeyUp (proof on Dev).
- Cmd+V parked: root on_key -> focus + invoke editor_menu.paste -> return true.
- Clipboard proofs: save with pbpaste, restore with pbcopy (name in report).
- Large catalog on Dev: c('set', name='screens/chat/invocations.luau::chat_invocations', value={"mock|here|sc-empty":{state,rows}}).
- Queue row idle: run, QueueMessage holdForTurnEnd, stop: queue paused, row stays.
- Focus on composer: caret blink is 20 frames per 10 s on base too.

Wrong today (found reading):
- queue_op: non-steering "send" calls SendQueuedMessageNow = interrupts. gpui: Steer and Send next both SteerQueuedMessageNow; only attachments -> SendQueuedMessageNow.
- placeholder is "Ask anything, @ to mention…", gpui "Do anything…".
- Menu at caret can cover typed lines; gpui: full pill width above the pill.

Row hand-offs: U16 stats/tok/s; U17 pills/tray; U18 model/effort pickers; U19 profile chip + drift; U20 compaction chip/card/failed words; U21 @thread rows + message rows; U22 annotations; U23 option picks; U25 /computer-use, effort tip, terminal dock.

Base numbers: $S/u15/bench-base-keep.txt (key via `key` did not insert text: redo keystroke bench with typed text once fork type lands; keep this base run for open and idle; need base key numbers with `type target` too).
