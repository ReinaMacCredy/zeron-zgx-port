# U6: wallpaper as a plugin, spike with numbers

## Verdict

**Does plugin-first hold for wallpaper? No. It holds on smoothness and fails on reach.**

- **Smoothness: no cost found.** On the same picture, the plugin and the built-in cannot be told apart at idle or in sidebar and zoom animation. Idle draws 0 frames and uses about 0.01 s of CPU per 30 s once settled, in every condition. The only difference is on a picture change: about 0.4 to 1.1 ms more CPU at p95, one-off (table 3).
- **Reach: the fork's main feature is out of reach.** The fork's wallpaper is a remembered folder that Cmd+U shuffles. zgx refuses to let a plugin draw a file outside its own folder unless the file came from this run's dialog (`lower.rs:4650`, seen live: "a plugin's images come from its directory or below"). A dialog pick does not survive a quit, and Zeron has no `folders` permission. So the plugin can shuffle only what you re-pick each launch.
- **Most of what remains needs core anyway.** Colour tint, composer cutout, chat continuation, frame paint, the fade's height and the Glass state are all outside a plugin's reach (see "What the API did not reach").

**Recommendation:** build folder, Shuffle and Cmd+U in core for U10, next to `wallpaper.keep` (`apps/zgx/src/settings.rs`) and `ui/screens/settings/wallpaper.luau`. The picture, Adjust and effects already live there. Plugin-first can stay the rule for features that fit inside a place, with one added check: confirm the plugin can read its data before choosing it. Do not ship this plugin as is: it takes Cmd+U for everyone and loses your picks at quit. The folder is untracked, for you to keep or drop.

## The difference, and what was built

| Fork behaviour (source) | Built-in | parallax-scenes | Plugin |
|---|---|---|---|
| One picture, Adjust, five effects, bottom fade | has | n/a | not rebuilt |
| Wallpaper folder that persists (`settings/wallpaper.rs`) | missing | n/a | **not reachable**; dialog picks for this run instead (not tried live, see below) |
| Shuffle with history cooldown of up to 8 (`wallpaper.rs` `choose`) | missing | random only | built, verified |
| Cmd+U (`settings.rs:2278`) | missing | n/a | built, verified; not rebindable |
| Crossfade 180 ms (`motion.rs:569`) | 320 ms | n/a | built at 180 ms |
| Hero 72% of height, 760 cap, top anchored (`shell.rs:2410-2412`) | whole pane | n/a | built, measured against the place's height rather than the window's |
| Frosted opacity 0.84 (`shell.rs:2410`) | no literal | n/a | built, does not follow the Glass switch |
| Colour tint, composer cutout, chat continuation, frame paint | missing | n/a | not reachable |

## Numbers

All runs: release build, `Zeron Beta Dev 61`, mock harness, New chat with one project, light theme, Glass on. Picture: the same 3840x3840 JPEG. Conditions rotated round robin, 3 runs each. Values are the median across runs of each run's percentile.

Columns, in ms:

- **interval**: time between drawn frames, inside a burst (gaps under 50 ms). The display is 120 Hz, so 8.3 is on time and about 16.7 is one missed refresh.
- **work**: the frame's time, including `present`, which waits on the window server. That is why p95 sits near 10 ms in every condition, with no wallpaper too.
- **CPU**: `work` without `present` and `wait`. This is the column that shows the app's own cost.

### Table 1: idle (30 s, 760x500)

| Condition | Frames per run | CPU seconds per run | Footprint MB | RSS KB | GPU image / layers / device MB |
|---|---|---|---|---|---|
| none | 0/0/0 | 1.48/0.01/0.01 | 157.5/154.5/155.7 | 376704/377904/378464 | 0 / 0 / 10.6 |
| builtin dither | 0/0/0 | 0.43/0.37/0.01 | 168.3/168.8/169.9 | 386096/387264/387984 | 8.8 / 3.8 / 23.5 |
| plugin dither | 0/0/0 | 1.46/0.01/0.01 | 168.7/168.9/170.0 | 386896/387264/388000 | 8.8 / 3.8 / 23.5 |
| builtin plain | 4/0/0 (peer reload) | 2.8/0.6/0.01 | 164.9/165.9/166.1 | 387248/387744/387984 | 8.8 / 0 / 19.7 |
| plugin plain | 0/0/0 | 0.55/0.01/0.01 | 164.9/166.0/166.1 | 387248/387744/388032 | 8.8 / 0 / 19.7 |
| parallax dither | 0/0/0 | 0.25/0.01/0.02 | 168.8/169.8/170.0 | 387264/387760/388048 | 8.8 / 3.8 / 23.5 |

**Idle does not redraw continuously.** A static wallpaper draws nothing and its dither shader does not tick. Every condition reaches 0.01 to 0.02 s per 30 s by run 3, which is 0.03 to 0.07% of a core. The larger values in runs 1 and 2 also appear with no wallpaper and came with almost no frames. I did not find their cause, and only one of them lines up with a logged reload. So this data does not point to wallpaper as the cause of Reina's CPU complaint.

At 1512x949, idle was 5 s per run with 15 runs. The settled value was again 0.01 to 0.02 s. Footprint was about 240 MB with dither, about 222 MB plain and 184 to 353 MB with none (those runs spanned a peer reload). A wallpaper costs about 11 MB plain and 14 MB with dither at 760x500, and about 38 MB plain and 56 MB with dither at the large size against the settled 184 MB, the same for built-in and plugin (GPU image 34.9 MB, layers 17.7 MB with dither).

Compare RSS across conditions with care: it only climbed over the session (276 MB at launch, 596 MB by the end), so later runs read higher regardless of condition. Use footprint instead. The climb came alongside repeated full reloads from peer saves (see Incidental findings).

### Table 2: sidebar toggled twice

| Condition | Frames per run | Interval p50 | Interval p95 | Work p50 | Work p95 | CPU p50 | CPU p95 |
|---|---|---|---|---|---|---|---|
| **760x500** | | | | | | | |
| none | 71/70/68 | 8.47 | 16.71 | 3.55 | 9.40 | 0.75 | 0.98 |
| builtin dither | 66/69/66 | 9.25 | 16.98 | 4.10 | 9.99 | 0.82 | 1.16 |
| plugin dither | 70/70/68 | 8.89 | 15.85 | 4.10 | 10.35 | 0.93 | 1.20 |
| builtin plain | 65/70/67 | 9.89 | 15.71 | 3.10 | 10.35 | 0.79 | 1.05 |
| plugin plain | 67/71/67 | 8.57 | 14.98 | 4.04 | 9.53 | 0.81 | 1.08 |
| parallax dither | 66/68/70 | 8.63 | 14.81 | 4.41 | 9.91 | 0.83 | 1.20 |
| **1512x949** | | | | | | | |
| none | 67/67/64 | 8.37 | 14.46 | 4.80 | 9.95 | 0.75 | 0.94 |
| builtin dither | 67/66/67 | 8.38 | 13.29 | 6.92 | 10.02 | 0.95 | 1.22 |
| plugin dither | 69/68/67 | 8.30 | 12.58 | 5.70 | 9.87 | 0.81 | 0.99 |
| builtin plain | 69/67/68 | 8.36 | 11.78 | 6.76 | 8.38 | 0.94 | 1.09 |
| plugin plain | 53/69/81 | 8.35 | 13.76 | 5.71 | 10.12 | 0.95 | 1.17 |

The spread between runs is as large as any gap between built-in and plugin, and neither wins at both sizes. A wallpaper adds at most about 0.2 to 0.3 ms of CPU at p95 over no wallpaper.

### Window-size change: `zoom` to 125%, then back

The driver has no window resize on zgx. `zoom` is the nearest action, because it changes the viewport.

| Condition | Frames per run | Interval p50 | Interval p95 | Work p50 | Work p95 | CPU p50 | CPU p95 |
|---|---|---|---|---|---|---|---|
| **760x500** | | | | | | | |
| none | 66/66/65 | 8.36 | 17.09 | 4.26 | 9.34 | 0.27 | 0.46 |
| builtin dither | 67/68/65 | 8.30 | 16.53 | 4.78 | 10.24 | 0.23 | 0.30 |
| plugin dither | 67/67/66 | 8.41 | 16.45 | 4.91 | 9.65 | 0.23 | 0.35 |
| builtin plain | 63/65/66 | 8.40 | 16.36 | 4.24 | 9.81 | 0.29 | 0.63 |
| plugin plain | 70/67/66 | 8.28 | 15.46 | 4.78 | 10.35 | 0.29 | 0.94 |
| parallax dither | 69/66/66 | 8.52 | 15.29 | 3.87 | 10.63 | 0.23 | 0.31 |
| **1512x949** | | | | | | | |
| none | 66/66/66 | 8.31 | 14.35 | 4.81 | 10.09 | 0.33 | 0.54 |
| builtin dither | 66/66/66 | 8.43 | 11.63 | 5.03 | 6.17 | 0.28 | 0.34 |
| plugin dither | 66/66/66 | 8.45 | 10.67 | 5.10 | 6.45 | 0.28 | 0.35 |
| builtin plain | 66/66/67 | 8.26 | 10.93 | 5.10 | 6.35 | 0.44 | 0.51 |
| plugin plain | 61/66/66 | 8.36 | 14.01 | 7.99 | 10.37 | 0.36 | 0.49 |

### Table 3: picture changed twice (w1 to w2 to w1, 700 ms apart)

| Condition | Frames per run | Interval p50 | Interval p95 | Work p50 | Work p95 | CPU p50 | CPU p95 |
|---|---|---|---|---|---|---|---|
| **760x500** | | | | | | | |
| builtin dither | 83/70/81 | 8.43 | 15.54 | 4.43 | 10.32 | 0.17 | 0.87 |
| plugin dither | 49/48/49 | 8.29 | 16.73 | 5.25 | 10.19 | 0.29 | 1.38 |
| builtin plain | 87/81/82 | 8.19 | 15.44 | 4.76 | 9.70 | 0.22 | 0.84 |
| plugin plain | 52/50/49 | 8.06 | 15.81 | 4.88 | 9.57 | 0.22 | 1.27 |
| **1512x949** | | | | | | | |
| builtin dither | 80/80/75 | 8.42 | 13.94 | 8.21 | 11.73 | 0.27 | 0.43 |
| plugin dither | 49/48/48 | 8.29 | 23.24 | 6.08 | 10.69 | 0.33 | 1.51 |
| builtin plain | 82/80/77 | 8.36 | 16.04 | 8.13 | 10.91 | 0.27 | 0.57 |
| plugin plain | 48/49/41 | 8.54 | 16.19 | 8.26 | 13.44 | 0.30 | 1.43 |

This is the only place the two differ.

- **Frame count is not a loss.** The plugin draws fewer frames because it crossfades over the fork's 180 ms and the built-in over 320 ms.
- **CPU p95 is 0.4 to 1.1 ms higher for the plugin**, repeatably. It is a one-off cost and well inside a frame. The likely cause is its nested presence and `Picture` being rebuilt in the plugin's VM, which I did not isolate.
- **The 23.24 ms interval p95 is a weak signal**, not a finding. With about 48 frames, p95 is the third-worst gap, and plugin plain at the same size reads 16.19. It may mean one extra dropped frame per crossfade at large size with dither.

### Pointer

A 120-event `replay` tape drew 1 frame in every condition. Twenty `hover` moves drew 2 frames in every condition, including parallax-scenes, whose springs should have animated. So pointer-following cost was **not measured**. The fork's wallpaper and this plugin do not read the pointer, so this row does not affect the verdict. Details are in `u6/hover.py` and `u6/runs*.jsonl`.

### How the measure over- and under-counts

- `frames` counts only frames that were drawn. Zero idle frames means no app redraw. It does not see the window server's own compositing, and it says nothing about a window that is covered, which draws no frames at all. `windows` was checked per run, and interactions drew frames throughout.
- `work` over-counts the app's cost because `present` includes waiting for the display. `CPU` under-counts the frame because it leaves out GPU time.
- GPU time could not be compared. `gpu_micros` appeared on only 6 to 7 of about 68 sidebar frames with a wallpaper, 55 of 71 with none, and 0 on swaps. So **shader cost on the GPU is not isolated**. Interval is the only evidence that it stays inside the frame budget.
- CPU idle uses the change in `ps -o cputime` over the window. `ps -o %cpu` is a decaying average, so it was sampled only at the end: 0.1, then 0.0 over a final 30 s idle with no wallpaper (0.01 s of CPU, RSS 619232 to 596496 KB). It read 45.4 right after a plugin reload.
- Samples are small: about 70 frames per action, three runs. Peers' Luau saves caused full reloads during measurement. Runs flagged by the `reloads` output: 760x500 run 1 builtin plain; 1512x949 run 1 plugin dither, run 1 plugin plain and run 2 none. They are kept in the tables. Other Dev apps ran on the same GPU, and that was not controlled.
- gpui itself was not measured, so nothing here compares zgx with gpui.

### Fixture and conditions

- The plugin drew `art/w1.jpg` from a temporary `art/` in its own folder, a byte copy of the file the built-in drew. That is the only path a plugin can draw from without the dialog, and it is the same `ui.image` path. The folder is now moved to `target/zgx-dev61/fixture-art`. To re-run, copy it back to `apps/zgx/plugins-builtin/zeron-wallpaper/art`.
- The built-in's image was set directly with `set`, skipping the native dialog and `wallpaper.keep`. The real path downsizes pictures larger than the screen, so its image may be smaller than this test's.
- The window was 760x500 for all 18 main runs. It then became 1205x500 and later 1512x949. I issued no resize and did not find out what did. A 3-condition pass caught at 1205x500 is in `u6/runs-wide.jsonl`; its last run changed size midway, so it is not in the tables.

### Exact commands

```sh
S=<scratch>; python3 $S/measure.py 3 runs.jsonl 30          # 760x500, six conditions, 18 runs
python3 $S/measure.py 3 runs-large.jsonl 5 none,builtin-dither,plugin-dither,builtin-plain,plugin-plain   # 1512x949
```

`measure.py` (kept in `.maestro/topic/zgx-port/u6/`) does this for each condition, through `target/debug/zeron app <cmd> --target "Beta Dev 61"`:

```sh
set '{"name":"shell_wallpaper_image","value":{"path":"<abs>/w1.jpg","name":"w1.jpg","w":3840,"h":3840,"x":0.5,"y":0.5,"zoom":1}}'
set '{"name":"shell_wallpaper","value":"image"}'              # built-in
set '{"name":"shell_wallpaper_plugin","value":"zeron-wallpaper"}'
set '{"name":"current","value":"art/w1.jpg"}'                 # plugin
set '{"name":"shell_wallpaper_effect","value":"dither"}'      # or shell_wallpaper_plugin_effect; "none" for plain
mark '{"name":"a"}'
sleep '{"ms":30000}'                                          # or the action below
click '{"node":"role:button \"Toggle sidebar\""}'
zoom '{"to":"125%"}'; zoom '{"to":"reset"}'
replay '{"node":"#shell-page","tape":"0.00 pointer -200 -120 moved\n..."}'
mark '{"name":"b"}'
frames '{"since":"a","until":"b","json":true,"n":2000}'
frames '{"since":"a","until":"b","json":true,"summary":true}'
memory '{"human":true}'; reloads; windows; errors
ps -o rss=,cputime= -p 98489
```

Raw data: `.maestro/topic/zgx-port/u6/runs.jsonl`, `runs-large.jsonl`, `runs-wide.jsonl`.

To re-run, edit `Z`, `PID` and `W` at the top of `measure.py` (session scratchpad, 98489, the wallpapers folder), and the pid and socket in the descriptor if the app was relaunched. `u6/z` wraps the CLI with `HOME=target/zgx-dev61/driver-home`, which holds Dev 61's descriptor alone (see Incidental findings); with the shared descriptor back, plain `zeron app ... --target "Beta Dev 61"` does the same.

## What the plugin API reached

Verified live on Dev 61:

- **Hot load, no rebuild.** A new folder under `apps/zgx/plugins-builtin/` loads on save, because the engine watches it (`crates/engine/src/plugins/mod.rs:714`). Built-ins are allowed what they ask, with no signing (`scan.rs:312`). No registration edit was needed.
- **Replacing `#new-chat-background`, with Zeron's effect over it.** Plain and dither both draw.
- **The real "Use as wallpaper" row and Effect select.** I clicked the switch and `shell_wallpaper_plugin` became `zeron-wallpaper`. Parallax's replacement then matched 0 and this one matched 1.
- **`ui.command` with `key = "cmd+u"`.** It is listed in the View menu and was not dropped. `key cmd+u` ran the shuffle.
- **History cooldown.** Twelve presses over six pictures gave w6 w5 w3 w2 w4 w1 w5 w3 w6 w2 w4 w5, so no picture repeated within 4.
- **Hero height, fade and 0.84 opacity on its own box**, 180 ms crossfade, and own locales (en and zh-Hans; `tools/i18n.py check`: 0 problems. Its one "still English" is a false positive: `problem.no_images` is Chinese and names PNG and JPEG).

**Not verified live: `ui.open_files` through `files`.** This is the only way the plugin gets pictures in real use. The native dialog cannot be driven with `zeron app`, and opening it would leave a stray panel on Reina's screen, so I never triggered it. By source, a pick is added to `picked` (`zgx-script/src/io.rs:326`) and allowed to draw (`lower.rs:4638-4643`). A zgx test proves this for a folder's file, not for `open_files` (`tests/plugins.rs:398`). Measurements fed the plugin through its `pool` and `current` states instead. To check by hand: View, Choose wallpapers, pick two or three images, then press Cmd+U.

## What the API did not reach

| Item | Why | Evidence |
|---|---|---|
| A folder of yours, remembered | A plugin draws only from its own folder or this run's picks. The `folder` setting gives a path that can't be drawn. There is no `folders` permission (`grants.rs:253-257`), and zgx says "Plugins keep no folders" (`docs/reference/state.md:390`) | Live: the plugin threw at draw time and was withdrawn after 12 errors |
| Match wallpaper colors | A plugin can't read pixels back (zgx `docs/plugins.md:135`), and there is no shared write to the theme (`grants.rs` `SHARED_WRITE` is the sidebar filter only) | Source |
| Composer cutout at 0.5 reveal | The place provides only `pointer`, and a ref gives only width and height (zgx `events.md:229`), so the composer's position is unknown | Source and shots: art shows through the pill |
| Fade over the hero only | Zeron's fade over the whole pane is outside the place. Fades multiply: alpha is `(1-y/pane)(1-y/hero)`, about 0.32 at mid-hero where gpui has 0.5 | Shots |
| Glass state | `ds/material`'s `ui.persist("frosted")` is per VM. Setting the app's to false left the plugin copies true, so 0.84 stays on when Glass is off | Live, `state` |
| Chat continuation, frame paint, inset backdrop | The place exists only inside a new chat's pane (`page.luau:238-259`) | Source |
| Shuffle button in Settings | Plugin pages are Zeron's. There is no button kind (`settings.rs:63`), so it lives in the View menu only | Source, shot |
| Rebinding Cmd+U in Keyboard settings | `screens/shell/keys.luau` lists the app's own | Source |
| Preloading pictures | No preload call exists. Fork shuffles swap in an already decoded picture, while a plugin's larger picture decodes off the main thread when first drawn (`docs/reference/media.md:31`) | Source; not measured |
| Appearance's picture and Adjust | Separate states: picking Image in Appearance takes the wallpaper back from the plugin, and the plugin can't read it. A picture has no per-image framing in the plugin | Source |
| Whether the plugin is in use | The row "has no value of yours", so Cmd+U works even when the wallpaper is off | Docs |

BMP and TIFF were not tested. The fork accepts them, and zgx's image docs list PNG, JPEG and GIF (WebP works, per parallax).

If a plugin route is still wanted, two host changes would open the folder. Both are core and neither is built:

- a `folders` grant, which still means re-picking each launch unless zgx keeps plugin folders;
- a host action that decodes from the `folder` setting and hands back a `host:<name>` image. I did not check that a plugin VM can read `host:` images.

## Files added

Nothing outside the owned scope in the repository, and no registration edit:

- `apps/zgx/plugins-builtin/zeron-wallpaper/zeron-plugin.json`
- `apps/zgx/plugins-builtin/zeron-wallpaper/init.luau`
- `apps/zgx/plugins-builtin/zeron-wallpaper/zeron.luau` (byte copy of `plugins-sdk/zeron.luau`, hashes match)
- `apps/zgx/plugins-builtin/zeron-wallpaper/icon.svg`
- `apps/zgx/plugins-builtin/zeron-wallpaper/locales/en.json`
- `apps/zgx/plugins-builtin/zeron-wallpaper/locales/zh-Hans.json`

Comments in `init.luau` were trimmed after the measurements; the code did not change. Nothing is committed. No Rust or Luau tests were run: there is no test for this plugin, and `cargo test` was left alone because a peer has Rust edits in the checkout. Checks were live driving, `errors`, `lint` (no line names the plugin) and `tools/i18n.py check`. Do you want a test added if the plugin stays? `hotkeys_tests.rs:62` and `examples_tests.rs:3885` hard-code the built-in lists and do not scan the folder, so by reading them they should not change; I did not run them.

Also created, under git-ignored `target/zgx-dev61/`: `wallpapers/`, `fixture-art/`, `proj-a/`, `moved-shots/` and `driver-home/`.

## Screenshots

In `.maestro/topic/zgx-port/shots/`. All were viewed except where noted. All are 1512x949 except the settings shot and the frost pair, which were taken at the sizes of the moment. The gpui comparison is from source only, since I was barred from driving a gpui app.

- `u6-plugin-plain.png`: the picture fills the card from its top and is gone by about 65% of the window's height. The composer pill is pale, because the art has mostly faded by then.
- `u6-plugin-dither.png`: the same with Zeron's dither over it, so the effect reaches a plugin's drawing.
- `u6-builtin-plain.png`: the picture runs the full pane height and fades at the foot, with a different crop. The art shows strongly through the pill in violet.
- `u6-builtin-dither.png`: the same with dither.
- `u6-none.png`: no wallpaper (not opened; captured as the third condition).
- `u6-plugin-settings.png`: the plugin's page with the row and Effect select. The shot I viewed had the description cut off at 200 characters ("...wallpaper here; Zer"), so I shortened it to 107 and retook it; the retake shows it whole.
- `u6-frost-on.png`, `u6-frost-off.png`: Glass on and off, captured for the frost test and read by pixel, not by eye. The picture stays at 0.84 in both.

Mismatches with gpui:

1. **No cutout under the composer in either.** gpui clears the art around the pill with a feather (`new_thread_background_mask.rs:130-165`) and reveals it at 0.5.
2. **Height.** The built-in is whole-pane, against gpui's 72% and 760 cap. The plugin matches the shape, but with the fade described above it reads lighter than gpui.
3. **Crop.** gpui fits to the pane's width from the top left (`shell.rs:2830-2840`). Both zgx versions lay the art at window width from the right edge.
4. **No frame paint or chat continuation in either.**

## Incidental findings

- **A refused picture withdraws the whole plugin.** `ui.image` of a forbidden path throws, rather than going to `fallback` or `on_error`, and after 12 errors the plugin is withdrawn until its next version. `ui.image_size` answers for the same path, so a plugin sees a valid size first. `apps/zgx/docs/plugins.md` only says to keep pictures in your folder.
- **The lent `ds/material` does not follow Settings → Glass in any plugin VM.** This also affects `ds/glass` as lent to Git and GitHub, if they use it (not checked).
- **`docs/plugins.md:600` names `ui.shared("zeron.window")`.** `rg` over `apps/zgx/ui` and `src` found no producer of that shared value, so the doc looks stale.
- **Live descriptors vanished.** `~/.zeron/run/ui-98489.json` and `ui-920.json` disappeared while both apps kept running and the inspect socket still answered, so `zeron app` could no longer see them. The cause is not established. `list_in` (`crates/mcp/src/ui_driver.rs:423`) deletes a descriptor on a refused connect, which could fit a brief refusal. If Dev 62's owner reports it missing, that is this. My workaround: I tried to restore the file in `~/.zeron/run`, and the dcg guard blocked the `mv`, so I did not retry there. Instead I ran the same `zeron app` CLI with `HOME=target/zgx-dev61/driver-home`, which holds a descriptor for Dev 61 only, so no other target could be reached. **Dev 61 is therefore still missing from the shared `zeron app list`.**
- **The new folder hot-loaded into every Dev app using this checkout**, including Dev 60 and 62 as far as the shared watch goes. It adds two View commands and Cmd+U there, and each of my saves reloaded them. Dev 62's log and state were not inspected.
- **With plugins loaded, every Luau save under `ui/` is a full reload.** `reloads` shows many such reloads from peer edits to `ds/transcript.luau` and `ds/markdown.luau`. RSS rose from 276 MB to 596 MB over the session. They rose together; I did not prove reloads caused it. This may be relevant to Reina's resource complaints and is worth its own look.

## Left running

Dev 61 is up, with the wallpaper off and the window at 1512x949. Its Plugins page still holds the stale "failed" notice from the path probe (`plugins.request`, under the plugin's first name, "Wallpaper folder"). The picture and effect states were left as the last pass set them.
