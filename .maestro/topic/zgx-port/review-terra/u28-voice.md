# U28 Voice secondary review

Reviewed HEAD `4b244feeb`. Slice: the Voice half of U28 in `599f5350b`, `d189ddc3e` and U28's part of `cad2f88f7`. The findings in `u28-review.md` are not repeated.

The finding that applies to every row: today's non-mock zgx build has `RECORDER = false`, so `capable` is false. That makes `Dictation.available()` false, which means no hold, no session and no download can start in a release build yet. V1, V2 and V4 are live in a mock Dev now, and in every build once `RECORDER` flips. V3 is live in a mock Dev now and in a recorder build later. None of them is reachable on a shipping non-mock build today.

| id | severity | file:line | claim |
| --- | --- | --- | --- |
| V1 | high (once the recorder lands; mock-only today) | apps/zgx/ui/ds/composer.luau:2348-2357 | Key down matches the physical key and key up matches the typed character. On a Dvorak or Colemak layout even the default ⌘D never releases, and the same happens for Space, arrow, ⌥ and Shift-digit shortcuts on any layout. Dictation keeps recording for up to 60 s and the same key can't stop it. |
| V2 | medium | apps/zgx/ui/ds/composer.luau:2328, 2348 | Nothing releases the hold when the field loses focus or the app is deactivated (gpui releases on blur and on the modifier's release), so recording goes on in the background. |
| V3 | low | apps/zgx/ui/screens/settings/voice.luau:176-204; apps/zgx/ui/screens/plugins/builtins.luau:91-97 | Turning Voice off during a model download doesn't cancel it: the 670 MB fetch runs on for a feature the user just turned off. |
| V4 | low | apps/zgx/ui/ds/dictation.luau:193-198, 311-327; apps/zgx/ui/ds/composer.luau:2367 | Key auto-repeat starts a new take after a fast failure: `complete` clears `hold` and `e.repeat` is never checked. gpui guards with `dictation_key` while the key is held. |
| V5 | low | apps/zgx/ui/screens/settings/shortcuts.luau:280; apps/zgx/ui/screens/settings/voice.luau:127-173 | A shell shortcut bound to the dictation keys while Voice is off collides silently once Voice is turned back on. |

## V1. The hold shortcut's release compares the typed character, not the key

**Scenario A: the default ⌘D on a layout that moves letters (Dvorak, Colemak).**
1. Key down: `combo_of` builds the combo from `e.code` whenever it is `KeyX` or `DigitX` (`shortcut_recorder.luau:58-62`). So the physical QWERTY-D key with ⌘ gives `cmd+d` and starts dictation. On Dvorak that key is labelled E, so the key the user sees as ⌘D does not start it.
2. Key up on that same key delivers the logical character. On Dvorak that is `e`. `shortcut_key` maps back to the physical key only for non-ASCII characters (`application.rs:7655-7657`: `character.is_ascii()` returns the key as is).
3. `"e" ~= "d"`, so the release never fires. This happens with no custom shortcut at all.
4. gpui localizes the binding through `key_equivalents` before matching (`crates/ui/src/composer.rs:3724-3730`), so its down and up agree.

**Scenario B: a custom shortcut, on any layout.**
1. In Settings → Voice → Change Shortcut, record ⌃Space, ⌥M, ⌘⇧1 or (on the Mac) ⌃↑. `M.refusal` accepts all four: Space and digits are never refused, ⌥ plus a letter is refused only when a command owns it, and arrows are refused only with ⌘ or ⌥.
2. Hold the key in a draft. Dictation starts, because `combo_of` builds the combo from `e.code` (the physical key).
3. Let go. The release is never recognised, so the take goes on listening. It stops only when:
   - the 60 s limit fires `finish` (`dictation.luau:250-254`);
   - the user clicks Stop;
   - the user presses Escape, which cancels and drops the speech.
4. Pressing the same shortcut again does nothing. `press` returns early because `ACTIVE[p] and hold.source == "key"` (`dictation.luau:313-315`).

**Evidence.**
- `on_key_up` takes the last token of the combo (`space`, `m`, `1`, `up`) and compares it with `string.lower(name)` (`composer.luau:2351-2354`).
- In the zgx runtime, `on_key_up` receives `key_name(k)` (`~/Code/zgx/crates/zgx-script/src/lower.rs:5175-5179`):
  - `Key::Space` becomes `" "`;
  - other named keys become their `Debug` names, such as `"ArrowUp"`;
  - characters stay as typed (`lower.rs:5038-5045`).
- The key is winit's `logical_key`, passed through `shortcut_key` (`~/Code/zgx/crates/zgx-desktop/src/application.rs:4992-4993`). That function maps a non-ASCII character back to the physical key only when Ctrl or ⌘ is held without Alt (`application.rs:7651-7657`). So on the Mac:
  - ⌥M arrives as `µ`;
  - ⌘⇧1 arrives as `!`.
- The recorder itself avoids this on key down: `shortcut_recorder.luau:58-61` says "The physical key, so ⌥ doesn't turn a letter into a symbol".
- gpui compares `binding.key` with `event.keystroke.key`, the unmodified key. It also releases when a bound modifier is let go (`crates/ui/src/composer.rs:3747-3775`).

**Why it matters.** The microphone stays live for up to a minute after the user thinks they stopped, which is a privacy problem. The shortcut also stops acting as a toggle while that take is running.

**Smallest fix.** Store `e.code` at press time and compare codes on key up. Any comparison by token inherits the layout problem in Scenario A. `on_key_up` gets only `key_name(k)` today, so this needs either the code passed to `on_key_up` (a zgx runtime change), or a release on any key up while `hold.source == "key"`, as gpui's `is_none_or` fallback does. Also release when one of the combo's modifiers is let go, as gpui does.

## V2. No release on blur or app deactivation

**Scenario.**
1. Hold ⌘D in a draft. The take starts.
2. While still holding, click anywhere else in Zeron's window, which blurs the field. Switching apps (⌘Tab, or clicking another app) has the same effect.
3. D's key-up goes to another app or another element. The composer's `on_key_up` never fires.
4. The take keeps listening for up to 60 s with Zeron in the background. It then finishes and writes the words into the draft the user has left.

**Evidence.**
- The field's `on_blur` is the mentions handler only (`composer.luau:2328`).
- The only `own.release("key")` call is in `on_key_up` (`composer.luau:2354`).
- Nothing in `ds/dictation.luau` reacts to focus or window activation.
- The desktop host drops synthetic key releases on focus changes (`application.rs:4961-4965`).
- gpui installs `cx.on_blur(... release_dictation_key)` when the key goes down (`crates/ui/src/composer.rs:3731-3733`), and it also releases on the modifier's release (`:3758-3775`).

**Smallest fix.** In the field's `on_blur`, call `own.release("key")` before `m.on_blur`. Also release on window deactivation, if the shell exposes it.

## V3. Voice off during a download leaves it running

**Scenario.**
1. On a mock Dev (or a recorder build), open Settings → Voice and turn the Dictation switch on. `primary()` invokes `voice.download` and sets `enable_after = true`.
2. While it downloads, turn Voice off in Settings → Plugins. The Voice page leaves the list and the mic is gone.
3. The host keeps fetching the 670 MB model. Nothing invokes `voice.cancel` when Voice turns off. The only callers are the switch and the test stub.

The comment at `voice.luau:194` says a download that ends after the page is left still turns Dictation on, so that consequence is by design and not part of this finding. The defect is only the missing cancel. Because of it, that designed enable also happens after the user has turned Voice off: when Voice comes back on, Dictation is already on.

**Evidence.**
- `rg 'voice\.cancel'` in `ui/` finds only `voice.luau:182` and the stub.
- The builtins effect only mirrors `builtins.voice` (`builtins.luau:91-97`).
- On the host, `start_download` and its loop don't know about the built-in (`src/voice.rs:237-296`).

**Smallest fix.** In `voice.luau`, add an effect on `Dictation.voice_on`. When it goes false while `model.downloading` is true, `tell("voice.cancel")` and set `enable_after` to false.

## V4. Auto-repeat restarts a take that failed fast

**Scenario.**
1. In a recorder build, the microphone permission is denied, or the host says `unavailable` or `failed` right away.
2. The user holds ⌘D. The first press runs `begin()`, then the host's event runs `complete("denied")`, which sets `hold = nil` (`dictation.luau:193-198`).
3. The key is still held, so auto-repeat sends `on_key` again. `own.press("key")` sees an inactive phase and no hold, and calls `begin()` again (`dictation.luau:316-323`).
4. Each repeat (about 30 per second) starts another host session or permission request. The status line flickers between Requesting and the failure.

**Evidence.** `composer.luau:2367` doesn't check `e.repeat`. gpui returns at once while `dictation_key` is held ("Auto-repeat while held", `crates/ui/src/composer.rs:3714-3716`), and that state lasts until key-up or blur, whatever the phase.

**Smallest fix.** In the composer's hold branch, return `true` without calling `press` when `e.repeat` is set.

## V5. A shell shortcut bound to dictation's keys while Voice was off

**Scenario.**
1. Turn Voice off. Settings → Shortcuts now allows ⌘D, because the refusal at `shortcuts.luau:280` needs `Builtins.on("voice")`. Bind ⌘D to a shell command.
2. Turn Voice back on. `Dictation.key` is still `cmd+d`. Nothing re-checks it, and neither page shows a conflict.
3. In a draft (once Dictation is available), the composer's hold branch runs before everything else in `on_key` (`composer.luau:2367`) and takes ⌘D. If the command is reached first through a menu key equivalent, dictation never starts instead.

Either way, one of the two bindings silently stops working in the composer. Appshots' hotkey has the same gap, through its `a.active()` gate in `voice.luau:165`.

**Smallest fix.** When Voice turns on, or when Settings → Voice or Shortcuts renders, check whether `M.refusal(Dictation.key)` returns a reason. If it does, show it on Voice's Shortcut row (and on the Shortcuts row for Hold to dictate).

## Checked, nothing found

- **`src/voice.rs` at HEAD** (read whole):
  - The download checks size and hash, writes `.part` and then renames, and writes `verified` last.
  - Cancel is checked in the read loop.
  - Without `capable`, `voice.download` refuses and nothing is fetched.
  - `voice.remove` refuses while a mock session is live.
  - The model folder is shared with gpui on purpose.
- **`ds/dictation.luau` at HEAD** (read whole):
  - `available()` needs Voice on, Dictation on, the model ready and `capable`.
  - A live take is cancelled when any of those goes false, and when the draft changes under it.
  - Words land only on the draft as dictation found it, so a typed edit is never overwritten. A take cancelled by an edit drops its speech, which matches gpui's `replace` refusal.
  - A stale host id is cancelled.
  - The `partial` branch is unreachable: the host never sends it.
- **Composer key path:**
  - Voice off, no recorder, or Dictation off: ⌘D falls through to the other handlers (`composer.luau:2367`).
  - Escape while dictating cancels.
  - The mic shows only for `own` sessions with `available()`. The only external `on_dictate` caller is `demos/composer.luau`.
- **Settings → Voice:**
  - Every host call is wrapped in `pcall`.
  - With `capable` false, the switch is inert and the Microphone row is hidden.
  - Remove refuses while `Dictation.busy`.
  - `M.refusal` covers commands through `ui.shortcut_owner`, Enter, the edit keys with ⌘, ⌘/⌥ with the move keys, and Appshots. On Linux it also checks the ⌘ form.
  - The recorder needs Ctrl, ⌥ or ⌘, so a bare letter can't become the hold key.
  - Codex voice device and style are written and not read. The checklist rows say "kept, not used" (no call in zgx yet), so I treated that as chosen behaviour.
- **Settings → Shortcuts:**
  - The Hold to dictate row is read-only and shows only while Voice is on.
  - The reverse refusal goes through `Dictation.is_key`.
  - The page is listed only while Voice is on (`settings/init.luau:66`).
- **Migration** (`src/migration.rs:465-477, 688-690`):
  - `toggleDictation` is carried when it isn't `mod-d`.
  - An unbindable or `none` value keeps `cmd+d`, as gpui's `valid_or_default` does.
  - `dictationEnabled`, `dictationInput`, `codexVoice` and `codexVoiceDevice` are carried.
- **When a persisted Voice-off takes effect:** `builtins.voice` (default `true`) is published by an effect in `screens/plugins/builtins.luau`. That module is required at the top of `screens/shell/rail.luau` and `screens/chat/composer.luau`, so it loads at startup and Voice-off holds from the first frame.
- **Locales:** `settings.voice.*`, `ds.composer.dictation.*` and `settings.shortcuts.dictation.*` have the same keys and placeholders in en and zh-Hans.

## Not reached

- The Voice tests (`ui/tests/voice.test.luau`, `voice_stub.luau`) were read only through their diff in `d189ddc3e`. I didn't check each test's assertions.
- The composer's voice track, clock and status-line rendering beyond the key path.
- Whether a zgx `ui.command` key is matched before or after the focused field's `on_key` on each platform, which decides which side loses in V5.
- Nothing was run (no app, no tests), as the brief requires. V1's ⌥ case rests on winit's macOS `logical_key` applying Option, which the recorder's own comment and `shortcut_key` assume. The Space and arrow cases follow from `key_name` alone.
