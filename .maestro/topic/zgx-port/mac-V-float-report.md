# mac-V: the floating device preview on zgx

Worktree `.maestro/worktree/mac-stretch`, branch `mac-stretch`. Commits:

- `0ae51ae3d` zgx Device: the floating device preview over the chat, as gpui's (feature, tests, locales, v2 copies)
- `145bdb141` zgx Device: a test that the float's Open in right panel opens a tab for a device whose tab was closed
- `7a4391e09` zgx Device: the float streams under `float-<chat>`; fixture and test notes trimmed to one line each

Not pushed. No cargo build or cargo test was run (disk nearly full, per the brief).

## What gpui does

Float (`crates/ui/src/device_panel/float.rs`):

- Constants (17-22): edge gap 12, corner radius 12, default box 320, min width 240, min height 150, handle inset 8.
- Source size (44-66): the hub's screen config, long or short side first by orientation. With no config, a 9:19.5 (iOS) or 9:20 (Android) placeholder.
- `fit_width` (68-76): the width is at least 240 and at least 150 x aspect, and at most the room's width and the room's height x aspect. Width and height are rounded.
- `clamp_origin` (78-89): the card stays 12 points inside the column on every side.
- `resolve_frame` (91-113): with nothing stored, the card is fitted from min(320, 320 x aspect) and placed in the top right corner, 12 points in. Otherwise the stored width and origin are clamped.
- `moved` (115-123): the origin plus the pointer's delta, clamped.
- `resized` (125-187): resizing keeps the device's aspect and anchors the opposite edge. The maximum is the room on the dragged side. A corner uses a projection formula (173).
- Shown or hidden (263-277): hiding drops the stream view and any gesture in progress.
- `sync` (279-309): if the device's session leaves the hub, the float sends Close (288-291).
- Gestures (326-377): `track` merges only x and y into the stored frame while moving (353-357), so a move in a narrow window keeps the stored size. The end of a gesture saves `device_float_frame` (372).
- Handle (379-466): a pill 8 points in from the top right, 32 tall. It holds two 24-point buttons, "Open in right panel" (panel-right glyph) and "Close floating preview" (x), and a 12-point grip with an 8-point dot in white at 25%. The buttons show at opacity 0 until hover or a gesture, and the dot shows the other way round.
- Resize handles (469-529): eight of them. The edges are 8 points thick, centred on the edge. The corners are 16 points square.
- Card (531-623): black at 90% under the picture, radius 12, a border in `theme.border` at 80%, `shadow_lg`. The stream view has no rail and is clipped to the card's corners.

Triggers (`crates/ui/src/shell/device_tabs.rs` and others):

- `auto_open_devices` (429-468): a session that is new since the first hub snapshot, and that no tab shows, opens a float when `device_auto_float` is on (462). With it off, it opens an automatic tab. The float path ignores `dismissed`. Only the tab path checks it (145).
- `float_device_tab` (328-343): the tab's More menu row "Float device over chat" (`device_panel/rail.rs:676-690`) floats the tab's device and closes the pane. The tab stays in the strip.
- `float_active_device_tab` (345-351): called from `toggle_right_pane` (`shell.rs:5443-5452`) when the user's toggle closes the pane.
- `open_device_float` (353-395): one float per chat, replaced on open. `close_device_float` (397-412) removes it and does not add the device to `dismissed`.
- `open_float_in_panel` (414-427): removes the float, calls `open_device_tab(.., automatic = false)`, and opens the pane if this is the panel's chat.
- `sync_device_visibility` (470-492): the float shows when the chat column is visible, the chat is active, and the pane does not show the same device. `chat_visible` is set at `shell.rs:20090-20095`: the chat route, gate ready, and the pane not expanded.
- Placement (`shell.rs:17905-17925`): in the chat column, below the title bar plus any split header, above the terminal dock.
- Settings: the "Auto-show floating preview" switch is at `settings/device_hub.rs:814-838`, default true (`settings.rs:2187`).

## What I built (Luau only)

- **`ui/screens/device/screen.luau` (new).** The tab's stream and touch code, moved out of `device/panel.luau` with no change in behaviour. It holds the stream/unstream effect (only while `visible()`), orient, the one-at-a-time input queue with moves merged, touch, keys (HID and Android codes), `raw_point`, and the picture. It also holds the shared `call`, `words` and `target_params`. The Device tab (`stream()`) and the float both use it, so nothing is duplicated. The tab keeps `key = tab.id`, so its stream and unstream calls are the same as before.
- **`ui/screens/device/float.luau` (new).**
  - gpui's geometry is ported exactly (`source_size`, `fit_width`, `resolve_frame`, `moved`, `resized`), with the same constants and rounding.
  - The per-chat record is the `ui.state` `device_floats`. The frame persists in `ui.persist("device_float_frame")` and is saved at the end of each gesture.
  - A module effect closes a float whose session leaves the hub.
  - `float_tab` is the More menu path: it opens the float, then `shell_view.set_files(false)`.
  - `View { chat, shown }` draws the card. It shows only while the chat is shown, the Device built-in is on, and the panel does not show the same device (through the `Float.showing` hook). The card has its own stream key `float-<chat>`, streams only while shown, and unmounts when hidden, which drops the stream and any gesture as gpui's does.
  - The handle pill, the grip, and the 8 resize handles (gpui's sizes, cursors `ns/ew/nwse/nesw_resize`) are all ported. The radius is `$radius.xl` (12) and the pill's radius is `$radius.lg` (8).
- **`ui/screens/device/panel.luau`.** It uses `screen.luau`. The More menu gains "Float device over chat" as its first row, before Close panel, matching rail.rs. A new `M.undismiss` is added.
- **`ui/screens/panel/init.luau`, with the same change in the v2 copy `ui/templates/zeron-v2/screens/panel/init.luau`.**
  - `follow` now dispatches the way gpui's `auto_open_devices` does: if a tab shows the device, nothing happens. Otherwise it opens a float when `device_auto_float` is on, else the automatic tab.
  - `open_device_tab(.., manual)`: a manual open clears the dismissal and turns to the tab that already shows the device.
  - It sets `Float.open_in_panel` and `Float.showing`, and adds `M.float_active_device_tab`.
- **`ui/screens/shell/fit.luau`.** `toggle_panel`'s close branch calls `float_active_device_tab` first. The `promote` branch, the fit hiding the pane, and the sidecar's `close_panel` do not float, as in gpui.
- **`ui/screens/shell/page.luau`, with the same change in the v2 copy `ui/templates/zeron-v2/screens/shell/page.luau`.** The float is mounted over the chat pane below the header: `TITLE_H - INSET` on v3, `TITLE_H` on v2, where the chat view starts. It is loaded through `pcall`, so a load failure never takes the shell down. It is shown while `route.current` is the session and the panel is not expanded.
- **`ui/screens/settings/device_hub.luau`.** The "Auto-show floating preview" row and its search entry are back, restored exactly as `d189ddc3e` removed them.
- **Locales.** New `device.rail.float`, `device.float.{label,open,close}` in `en.json` and `zh-Hans.json`. The `settings.device_hub.float.*` strings already existed.
- **Fixture `ui/panel_fixture.luau`.**
  - A 600x600 chat-column stand-in hosts `Float.View`. `test_float_column`, `test_float_chat_shown` and the `#float-to` drop point drive it.
  - `require("@app/screens/settings/device_hub")` is loaded so `device_auto_float` exists, as it does in the app.
  - A new `test.float_active_device_tab` command.

v2 files changed: `templates/zeron-v2/screens/panel/init.luau` and `templates/zeron-v2/screens/shell/page.luau`. They were not blessed, per the brief.

## Settings table

| gpui `ui-settings.json` key | zgx store key | state |
|---|---|---|
| `deviceAutoFloat` (default true) | `screens/settings/device_hub.luau::device_auto_float` | Existing and migrated. Its switch is listed again. |
| `deviceFloatFrame` | `screens/device/float.luau::device_float_frame` | New. Not migrated: `src/migration.rs:190` still says `Home::None` (see "Left"). |

## Tests and their falsification

Filters: `evice` 73/0, `panel` 85/0, `picker` 25/0, `stream` 7/0, `Device hub` 1/0. These were run after the final commit.

Each falsification broke the code in the working tree, ran the test, and restored it from the file's text. `git diff HEAD -- apps/zgx/ui` was clean after each (script at `/private/tmp/claude-501/-Users-reinamaccredy-Code-zeron-fork/e1e8f0cb-9248-4500-9fd3-98322f7a1570/scratchpad/falsify/run.py`).

New tests in `ui/tests/device_float.test.luau`:

1. **"an agent's device floats over its chat with Auto-show floating preview on: ..."**
   - Checks: the float shows at `348,12 240x522` (gpui's corner and size for the stub's 196x426 screen in the 600x600 column). No tab opens and the picker stays. `stream:Pixel_9` is called once. A click on `#device-float-screen` sends touch begin/end at 0.50. The agent closing the device closes the float.
   - F1: the dispatcher always opens a tab, so the test fails.
   - F7: the session-gone close is removed, so the test fails at the close check.
2. **"with Auto-show floating preview off, an agent's device opens a tab and no float".**
   - F2: the setting is ignored, so the test fails.
3. **"the device float hides while the panel shows the same device or the chat isn't shown, ..."**
   - Checks: More → Float device over chat records the float but hides it while the panel shows the same device. Hiding the panel shows it (a second `stream:mock-iphone`). Hiding the chat removes it and `device_frames` empties (unstreamed). Showing the chat again streams a third time.
   - F3: `showing` is ignored, so the test fails.
4. **"dragging the device float's handle moves it and an edge resizes it, ..."**
   - Checks, with expected values computed from gpui's formulas in Python:
     - The bottom edge dragged down gives `323,12 265x576`: the height is clamped to the column and the card is pushed left to stay inside.
     - Dragged up past the minimum, it returns to `323,12 240x522`.
     - The grip dragged to the far bottom left clamps to `12,66 240x522`, and `device_float_frame` is `12,66,240,522`.
     - A 250-wide column fits it to `12,66 226x491`. A move there gives `12,12 226x491` while the stored frame keeps `240x522`.
   - F4: no clamp, so the test fails.
   - F5: the vertical edge ignores the aspect, so the test fails.
5. **"the device float's Close takes it away; Open in right panel puts it in a Device tab, the picker's".**
   - F6: Close does nothing, so the test fails.
6. **"the pane's toggle closing it floats the device its active Device tab shows".** This test drives `Panel.float_active_device_tab`, the function `fit.toggle_panel` calls.
   - F9: the function does nothing, so the test fails.
7. **"the device float's Open in right panel opens a tab for a device whose tab was closed before".** In gpui, the float ignores `dismissed` and the manual open clears it.
   - F8: Open uses the automatic path, so the test fails.

Changed tests:

- `device_tab.test.luau`, "a device the chat's agent opens comes up in a Device tab ...": sets `device_auto_float` false first, as gpui's own test does.
- `device_hub.test.luau`, "device hub settings: a failed update says so; Auto-show floating preview switches device_auto_float": the row is present, the switch is on, a click sets the state to false.
  - F10: the row is removed, so the test fails.

Full `zgx test ui` (run at `145bdb141`): 1495 passed, 8 failed.

- Two are on the brief's known red list: `a settings link (About's rows)` and `About says which Zeron this is`.
- The other six also fail at the base commit `c78b5e6f9`. I checked them on an archive of `apps/zgx/ui` at that commit, run with the same CLI, so they predate this work:
  - `Browser annotate off ...` (`Mounted:commands` is missing from the test CLI)
  - `thousands archived ...`
  - `a thousand tasks ...`
  - the three `kinds: ...` tests in `transcript_kinds`

`7a4391e09` changes only a stream key and comments; `evice` was re-run after it: 73/0.

## Left, with the reason

- **No screenshots, no frame counts, no visual comparison with gpui.** The brief forbids cargo builds, so no Dev was launched. The shell mount in `page.luau` (v3 and v2) is checked only by Luau loading and by reading the code; the fixture mirrors it. Colours not sampled: the card black 90%, the border `$border` (gpui uses the border at 80% opacity), the pill `$surface.raised` plus `$shadow.lg`.
- **`deviceFloatFrame` migration.** `apps/zgx/src/migration.rs` is being edited by another lane in this worktree (it shows as modified), and changing it needs `cargo test`, so it still says `Home::None` at line 190. The follow-up: `Home::Persist(&["screens/device/float.luau::device_float_frame"])`, plus a `DEFAULTS` row with `null`.
- **Menu glyph.** The "Float device over chat" row uses the `widget` glyph. zgx's `ds/icon` has no picture-in-picture glyph, and adding one means regenerating `ds/icon_svgs` through `tools/icon_svgs.py`.
- **Not ported:**
  - gpui's `focus_device`, where the sidecar's device chips focus the float.
  - Pruning the floats of deleted chats (`prune_device_shell`). A float still closes when its session leaves the hub.
  - Keyboard focus moving into the float when it opens.
  - The float's input errors are dropped (`on_error` is a no-op). gpui's float has no error line either.
- **Split view.** The float is placed in the shell's `pane`, which `splits.place` puts over the focused chat's box. This is unverified on a running app.
- **The two shell hooks are checked only by reading the code.** These are `fit.toggle_panel` calling `float_active_device_tab`, and `float_tab`'s `set_files(false)` ("floating closes the pane"). The fixture has no shell route, so test 6 calls `Panel.float_active_device_tab` directly.
- **A manual open leaves the picker tab.** gpui's manual `open_device_tab` removes an idle picker tab when another tab already shows the device (`device_tabs.rs:160-164`). zgx's manual open turns to the tab that shows the device but leaves the picker in place.
- **Persistence timing.** gpui saves the frame debounced at the end of a gesture; zgx sets `ui.persist` once at the end of each gesture.
