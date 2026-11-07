# U18 review: model picker and effort slider

Reviewer: an independent pass over `git diff a49624c b67bf28 -- apps/zgx`. It started on the uncommitted tree, which the Lead then committed unchanged as b67bf28. Line numbers are for b67bf28.

I formed these findings before reading `u18-report.md`, then checked its claims against them (last section).

How the findings were proven:
- Probe tests ran on a scratch copy of `apps/zgx/ui`, at `/tmp/claude-0/-home-user-zeron-zgx-port/df3fda32-3810-5b0a-93dc-00e8a8ea752f/scratchpad/zgx/ui/tests/zz_probe.test.luau`. No repo file was edited.
- One live mock Dev ran with the repo's UI. I quit it.

## Findings, by severity

### 1. CRITICAL: Escape on the switch dialog hangs the app and its memory grows without bound

- **Where:** `apps/zgx/ui/screens/chat/model_switch.luau:150-160`, in the `M.use` effect. When `open` falls without an answer, it calls `opts.back()` synchronously.
- **What happens on Escape:**
  - Escape closes the dialog through `ui.modal`'s `on_close` (`ds/dialog.luau:106`).
  - The effect runs inside that close and calls `back`.
  - `back` bumps `shared.open_model` (composer) or `open_picker` (lane) and opens the Dropdown popup, still inside the modal's Escape handling.
- **Scenario:** a chat with history, open the picker, pick another model, see "Switch model?", press Escape.
  - Live mock Dev (Linux/Xvfb): the app went to 100% CPU and stopped answering `zgx inspect`. RSS reached 11 to 12 GB within about a minute, and I killed it before it ran out of memory.
  - `zgx test ui`: the same steps followed by `app:key("Escape")` never return. The runner times out, even with no frames after the key.
- **Cause, bisected on the scratch copy:**
  - With `opts.back()` replaced by a no-op, Escape returns at once.
  - With it deferred (`ui.after(0, function() back() end)`), Escape returns: the dialog is gone, the picker is back, and the model is unchanged.
  - Key `2` (which calls `no()` from a button key handler) does not hang. That is why the existing test passes.
- **Fix:** defer `back` out of the modal's close, for example `ui.after(0, back)`, in both callers (`composer.luau:982`, `lane_tab.luau:371`), or once in `model_switch.luau`. Add a test that presses Escape on the dialog: none exists, so the report's "Escape through ds.Dialog's own close" was never exercised.
- **Same path, unchecked:** a backdrop click also goes through `on_close`. I could not reach the backdrop in the harness, because `#model-switch` covers the transcript.

### 2. HIGH: Tab to "No, go back" and Enter switches the model

- **Where:** `model_switch.luau:177-187` (`keys`) and `:199` (`on_key = keys` on both option buttons).
- **Cause:** `keys` maps Enter to `yes()` whatever has focus, and it is attached to the No button too.
- **Scenario, in a probe:** open the dialog, press Tab (focus lands on `#model-switch-no "No, go back"`), press Enter.
  - The calls show `configure:s1:harness=claude-code;model=sonnet;note=Model changed from Opus to Sonnet.`
  - A provider switch (a fresh session; the old one is closed) lands on the same keys.
- **Fix:** on the No button, make Enter call `no()`, or let Enter activate the focused option and keep "Enter is yes" only on the column, when no option has focus. Add a test: Tab, Enter, no `configure`.

### 3. HIGH: a model-null chat whose agent isn't listed takes the previous chat's model, and on send switches provider silently

- **Where:**
  - `composer.luau:203-213`. `resolve_model` finds nothing, so `v` is nil, `locals.model` and `locals.effort` keep the last chat's values, and `applied` copies them.
  - The send at `composer.luau:689-699`: `opened.model == nil` gives `req.model = model:peek()` and `req.harness` from that stale model.
  - On the host, `chat.rs` send (`switching = chat.harness != config.harness`) then writes `setChatConfig` with a provider divider.
- **Scenario, in probes on `chat_fixture`:**
  - Open s1 (Opus or Sonnet), make s3 model-less on `codex`, a harness the catalog doesn't list yet, open it, and type "Hey" then Enter.
  - The chip reads `opus high`.
  - The calls show `send:s3:Hey,took:s3:claude-code|opus|high`: the Codex chat is moved to Claude Code with no dialog.
  - In real use, the catalog is `ready` once any agent has answered, so a Codex or ACP chat opened while its listing is slow, has errored, or is on another device's catalog hits this. The chip shows another chat's model for it meanwhile.
- **Fix:** when `resolve_model` finds nothing, set the chip to nil (the picker then shows its loading or "Select" state) rather than keeping the last value. Only fill `req.model` and `req.harness` at send when the model was resolved from this chat's harness. Never send a model whose `harness ~= s.harness` without the dialog.

### 4. MEDIUM: last used model and level are learnt from viewing chats, not from new-chat picks

- **Where:** `ds/model_picker.luau:362-380`. The effect writes `LAST_MODEL[harness]` and `LAST_EFFORT[model]` whenever the bound model or effort changes. Every mounted chip runs it (the picker is the chip, mounted while closed), on every chat the composer follows, and in every lane or pane.
- **How it is used:** `on_choose` (`:2290-2298`) and `go_to_agent` (`:567-589`) apply it to new chats.
- **gpui:** `remember_model` and `remember_reasoning` only on a new-chat pick (`pickers.rs:3740-3756`, `pick_reasoning` `:3845-3858`).
- **Scenario:** view an existing chat running Opus at Low, go to New chat, pick Opus: it starts at Low. Tab to an agent on a new chat opens on whatever model was last viewed there, not last picked.
- **Fix:** write `LAST_*` only from the picker's own pick, slider and Tab actions while `committed()` is false.

### 5. MEDIUM, by reading, not driven: focus returns to the draft on every close, a click outside included

- **Where:** `ds/composer.luau:1479-1493`, an unconditional `ui.after(0, field:focus())` on the falling edge of `picker_open`.
- **gpui:** `dismiss` (`pickers.rs:2678`, "Outside clicks and navigation keep focus at the clicked destination") returns composer focus only through `animate_close` (Escape, a pick, the chip).
- **Risk:** in a split pane or side chat, with the picker open in pane A, click into pane B's draft. The picker closes, and the deferred focus may pull the keys back to A.
- **Counter-evidence:** the report says a press on the sidebar Search kept its focus on Linux. That target is a modal palette that focuses itself; a pane's plain textbox is unproven. I could not stage two textboxes in `lanes_fixture`, which has only one.
- **Fix:** return focus only when the close came from Escape, a pick or the chip (have Dropdown say why it closed), or skip it when focus has already moved.

### 6. LOW to MEDIUM: "has history" is narrower than gpui's, so some chats with history switch without asking

- **Where:** `model_switch.luau:89-99`. It counts only rows whose role is not `system` or `switch`.
- **gpui `chat_has_history` (`pickers.rs:3790-3801`)** also counts:
  - a transcript not yet replayed;
  - pending echoes;
  - any system entry with a Handoff part. zgx maps handoffs to role `switch` or `system` (`chat.rs:4070-4131`), so they are excluded here.
- **Scenarios:**
  - A pick in the first moments after opening a long chat, before its transcript arrives, lands with no dialog and no divider.
  - So does a pick on a handed-off chat whose only entry is the handoff packet.
- **Fix:**
  - Treat "messages not loaded for this id" as history.
  - Count a `system` row with `line == "handoff"`, and `switch` rows that carry a handoff, as history.

### 7. LOW: the provider-switch wording differs from gpui's

- **Where:** `model_switch.luau:119-121`.
- **gpui's `pick_foreign_model` (`pickers.rs:3765-3772`)** sets `pending.from` to the **provider** label. Its dialog therefore reads:
  - "No, keep Claude Code"
  - "Keep Claude Code for this chat."
  - "A divider marks where Claude Code stopped."
- **zgx** passes the model label: "No, keep Opus 5.5" and so on.
- **Fix:** pass the agent name `a` for `provider_no`, `no_detail` and `provider_yes_detail` in the provider branch, or name it as a kept difference.

### 8. LOW: transcript divider notes are hard-coded English

- **Where:** `model_switch.luau:122-123` and `:130-133`.
- These match gpui, which also writes English (`zeron_proto::model_switch`), and they persist in the synced doc, so this is fine as a gpui-parity choice.
- They are the only user-visible strings in the file outside `locale`. Say so in the report so it is not taken for a missed key.

### 9. INFO

- **New-model notice, extra windows:** the notice runs in every window (a module-level `ui.state` and effect, `model_switch.luau:35-66`).
  - A second window opened later skips what is already standing (intended).
  - Two windows open together both post. The OS tag `zeron-new-models-{seq}` should merge them; check on the Mac.
- **New-model notice, OS notifications only:** it posts only while desktop notifications are on (`v.desktop ~= false`). gpui pushes an in-app banner through `AppState::announce_new_models`. Check whether that one is gated the same way.
- **Light theme slider:** the light theme keeps tint .3 and ring .45 (`ds/themes/zeron-light.json:169-170`) against the locked .14 and .3. This predates U18 (present at a49624c), the report names it, and it is on the Mac list (U18-M4).

## Checked and found fine

- **Locked slider numbers, `ds/effort_slider.luau`:**
  - Rail 28, full round. Thumb 44 x 32, fixed size, press layer on `$zeron.slider.press`.
  - Field: 3 rows (8-point cells in 28). Tint .14 and ring .3 come from tokens.
  - Motion: 12 fps; 220 ms crossfade (presence enter and exit). The thumb follows the pointer while held and settles in 140 ms `out(3)`. Hover ghost present.
  - The ramp ends at the thumb's left edge (`pos - 22`); the fill runs to centre + 14.
  - Fast mode: `to` +.12, `wander` +.1, drift x 2.5, a halo breathing at 12 fps. The 2 x 6 ticks sit between the ends only.
  - The field's loop is on the node and goes with the panel. Reduced motion is checked at mount: no drift, a static halo.
- **Host changes:**
  - `chat.rs` `announce`: monotonic `seq`, capped at 8. `announceIds` absent or empty is a no-op. The seed path indexes a null safely.
  - The new `announced` and `tabs` catalog fields are additive: an old UI ignores them, and the new UI reads absent as `or {}` and `c.tabs or c.harnesses`.
  - `notifications.get`, `ui.notify` and `haptic.step` are all inside `pcall`, so an old host reads them as absent.
  - `carried_settings.rs` maps `compactModelPicker` to `ds%2Fmodel_picker.luau%3A%3Amodel_picker_compact.json`. That matches `ui.persist("model_picker_compact")` and gpui's camelCase field (default true).
  - Ran `cargo test --bin zeron-zgx -- the_picker_has_a_tab carried`: 7 passed.
- **Persistence:** `model_favorites` is unchanged, so stars survive. The new keys are `model_picker_compact`, `model_last_used` and `model_last_effort`. `chat.composer.picks` (`M.picks`) is gone, with no reference left in `ui/`.
- **Locales:**
  - Every `locale.s`, `ui.t` and `t(...)` key in the changed files exists in both `en.json` and `zh-Hans.json`. The key sets of the two files are equal.
  - Placeholders match, except that the zh plural has no `one` branch, which is correct for Chinese.
  - `ds/locale_en.luau` was regenerated for the `ds.*` keys. The removed `star`, `unstar` and `reasoning` keys have no users.
- **v2 copies:** the added and removed lines of `templates/zeron-v2/{ds/tokens,screens/chat/composer,screens/chat/lane_tab}.luau` equal the defaults' line for line.
- **Picks on the right chat:**
  - The dialog state is keyed per chat (`chat_model_switch_{key}`: `page` or the lane's chat id).
  - The lane's out effect writes `store.configure(chat, …)` for its own chat only, and only once it has been sent.
  - Seed and out effects don't echo the seed back: writes during a flush are deferred until the seeding effect ends (zgx `reactive.rs` `deferring`).
  - The probe "what a chat shows on arriving is not written back" holds.
- **Model-null default with the catalog listing the agent:** `applied` holds the resolved value, so opening the chat writes nothing back, and the chip shows the first listed model, as gpui's `default_model` does.
- **Dropdown:** removing `expanded` and `on_expand` leaves no other Dropdown caller using them (the other `expanded =` are accessibility props). `take` runs before `value:set`, for ⌘N picks too.

## The report's claims, checked

- **"No (2, or Escape through ds.Dialog's own close) … the picker opens again":** true for 2. Escape hangs the app (finding 1); no test presses Escape there.
- **"The chip shows the default on a model-null chat":** true only when the catalog lists that chat's agent (finding 3).
- **"A press outside … the target keeps focus (it did on Linux, with the palette's search)":** plausible for the palette. Unproven for a pane's draft (finding 5); it is on the Mac list as U18-M-something.
- **Slider numbers, v2 parity, locales, carried setting and host tests:** confirmed.

## Left behind

- The scratch copy and probe logs are under `/tmp/claude-0/-home-user-zeron-zgx-port/df3fda32-3810-5b0a-93dc-00e8a8ea752f/scratchpad/`.
- The mock Dev is quit. `/tmp/cloud/dev` holds its fresh data dir, with a `demo` project.
