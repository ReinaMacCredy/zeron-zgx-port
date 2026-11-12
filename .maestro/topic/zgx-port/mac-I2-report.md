# Lane I2 report (Mac stretch round 2)

## 1. Transcript rail lit by a panel opening or closing: DONE, 796b5e468

- What: the rows rewrapping to a new width move the list's offset (to_end while held at the end, keep_reading / settle at the reading place). `ds/rail.luau` read any offset change as a scroll and showed the thumb for 1.4 s. Rail now takes `placing: (() -> boolean)?`; the transcript passes `ui.now() < resizing_until` (its existing 300 ms window, renewed on each width/height change).
- Test (Rust, the Luau tests can't read an opacity): `transcript_kinds_tests::a_panel_easing_open_or_shut_shows_no_scrollbar_over_the_transcript`. Long chat (s1) at 1000x700, rested 2 s, then the width eased 1000 -> 640 -> 1000 in 12 steps each with real time between frames; rail opacity must stay < 0.01 through and 600 ms after; then a real scroll must still show it (> 0.5), so a rail that never shows fails too.
- Falsified: with `ZERON_ZGX_TEST_UI` pointed at a copy of `ui/` holding HEAD's `rail.luau` and `transcript.luau`, the test fails: "the rows rewrapping to 940 wide lit the rail (0.23997371)". With the fix: passed 4 of 4 runs at load ~30.
- Luau: `zgx test ui scrollbar` 1/1, `rail` 18/19, `transcript` 19/19. The one red (`kinds: a resolved file link has its trailing glyph...`, transcript_kinds.test.luau:50, expected 0 joiners to be 6) fails identically on the no-fix copy: not from this change.
- d91cefe5c added a scrolled-up pass (eased and in one step). Run alone on the no-fix copy it stayed green both ways: headless, the scrolled-up reading place never lit the rail, so it guarded nothing and 36ce10d2a took it out. Kept: the width changed in one step while at the end, which fails alone on the no-fix copy. 36ce10d2a also drops the comments I had added (rail Props, test helpers). Final test: passes on the worktree, fails on the no-fix copy.
- Dev 75 (release, mock, chat "long one" held at its end), Sidecar folded / unfolded, frame-id deltas read through `zeron app frames` (machine load 30-50, the Dev itself idle):
  - with the fix: idle 10 s = 0 frames; each toggle 35-53 frames in its first 0.6 s (the Sidecar's ease), then 0, 0, 0, 2 frames over the next 2.4 s.
  - without (same binary, `ZERON_ZGX_UI` = the no-fix ui copy): idle 0; each toggle 37-51, then 31, 32, 32 frames over the next 2.4 s (the thumb's linger and fade).
  - Shots 0.8 s after a toggle: `mac-I2/rail-nofix-after-fold.png` shows the thumb at the right edge; `mac-I2/rail-fix-after-toggle.png` shows none.
- v2 copies: none (zeron-v2 keeps only ds/sidebar.luau and ds/tokens.luau).

## 2. ds.Icon colour audit (callers that pass `color`, now honoured since 2aad1dd64)

Brace-aware scan of `apps/zgx/ui` (tests excluded): 17 `Icon { ... color = ... }` calls. Code parity against gpui (token map: gpui `text_faint` = `$text.tertiary`, `text_muted` = `$text.secondary`):

| zgx caller | colour | gpui source | gpui colour | code match |
|---|---|---|---|---|
| ds/html_card.luau:687, 757 globe 12 | $text.tertiary | transcript/html_card.rs:513, 667 GLOBE 12 | text_faint | yes |
| ds/html_card.luau:892 open-app check 14 | $text.secondary | transcript.rs:10179 CHECK 14 | text_muted | yes |
| ds/html_card.luau:938 open card globe 22 | $accent | transcript.rs:10351 GLOBE 22 | accent | yes |
| screens/inbox/init.luau:154 banner bell 16 | $text.secondary | inbox.rs:365 BELL 16 | text_muted | yes |
| screens/tasks/card.luau:129, 169 missing-image gallery | $text.tertiary | tasks/images.rs:289 GALLERY | text_faint | yes |
| screens/tasks/card.luau:191 thumb remove close 10 | #ffffff | tasks/images.rs:319 CLOSE 10 | white | yes |
| screens/tasks/init.luau:97 done check 12 | #ffffff | tasks.rs:950 CHECK 12 | white | yes |
| screens/tasks/init.luau:142 missing-image gallery 14 | $text.tertiary | tasks/images.rs:289 / spine.rs:1238 | text_faint | yes |
| screens/device/panel.luau:263 platform status 16 | $success / $text.secondary | device_panel/setup.rs:257 | success / text_muted | colour yes; glyph differs: zgx `check-circle`, gpui `CHECK` |
| screens/device/panel.luau:455 step done check 12 | $success | device_panel/setup.rs:225 CHECK 12 | success | yes |
| screens/device/panel.luau:652, 1374 smartphone 24 | $text.secondary | device_panel/loading.rs:76 SMARTPHONE 24 | text_muted | yes |
| screens/device/panel.luau:737 smartphone 15 | $text.secondary | device_panel/mod.rs:920 SMARTPHONE 15 | text_muted | yes |
| screens/settings/device_hub.luau:198 check line 12 | $text.secondary / $zeron.tone.danger.ink (= {danger}) | settings/device_hub.rs:292 | text_muted / danger | yes (Settings page: lane J/K's, not touched) |
| screens/skills/init.luau:44 tile mark | raw per theme | (lane G, verified) | | yes |

Every caller names the colour gpui names. What remains is token value differences, checked by pixels below.

### Pixels (Dev 75 zgx release vs gpui Dev 83, mock, 1502x903; zgx shots are 2x, gpui 1x; colours are the box's most common pixels)

| spot | zgx dark | gpui dark | zgx light | gpui light | verdict |
|---|---|---|---|---|---|
| Tasks done check, white on accent (`tasks/init.luau:97`) | glyph 255,255,255 on 146,119,176 | glyph white on 136,125,238 (`crop-gpui-dark-check.png`) | 255,255,255 on 122,85,196 | 255,255,255 on 87,68,223 | glyph right. The accent behind it differs on purpose (zgx's dusk violet, `zeron-*.json` "accent", commented as a choice) |
| Device setup platform ready (`device/panel.luau:263`, $success) | 52,211,153 | 106,208,157 (1x, antialiased; gpui's Zeron dark success is #34d399, same as zgx) | 18,128,92 | 60,126,68 (gpui Zeron light success #15803d) | dark right. **Light: token value differs** (below). **Glyph differs**: zgx check-circle, gpui plain check |

Shots: `mac-I2/tasks-{zgx,gpui}-{light,dark}.png`, `mac-I2/device-{zgx,gpui}-{light,dark}.png`, crops `crop-*-dark-check.png`.

Findings, not fixed (no caller is wrong):
- zgx light `$success` is ~#12805c (teal, from zgx's base light theme; `zeron-light.json` does not set it), gpui Zeron light is #15803d (`crates/theme/src/builtins.rs:299`). Every `$success` user in light is affected (device checks, task Done words, PR open, tone.success). A fix would be one `"success": "#15803d"` line in `ds/themes/zeron-light.json`. zeron-v2 keeps no copy of that file (its `ds/` holds only sidebar.luau and tokens.luau). Left to the Lead because it changes surfaces other lanes own.
- `device/panel.luau:263` draws `check-circle` when a platform is ready; gpui's `device_panel/setup.rs:257` draws `CHECK`. This is lane H2's file and has their uncommitted edits, so I sent it to them. H2 has since fixed it in 282f6c60c (a plain check, as gpui; shot shots/macH2-device-setup-check-zgx.png).
- Not shot (state not reachable on a mock Dev without seeding I could not do cheaply): html card globes and open-app check (needs an html page in a reply), Inbox banner bell (no "need you" item on either Dev), Tasks missing-image placeholders and thumb remove (need a task with a broken image), device smartphone placeholders (loading / stream failed), Settings device hub check lines (lane J/K page). All name the same gpui token at code level (table above). Lane G's sample says `$text.tertiary` reads 115 against gpui 133 on To do words: a token value difference that would show on the tertiary glyphs too.
- Idle on Dev 75 before any of this: 0 frames over 10 s.

## 3. U27-M7 carried settings: PASS on the migrate path; the Beta path was not run

- Blocker before: carried settings run only on `Build::Beta`, and `ZERON_ZGX_MIGRATE` is read only by debug builds (`src/dev.rs`, `src/migration.rs:1057`); `scripts/run-zgx-dev.sh` builds release, no beta. The migrate path needs no Beta build. Run: a **debug** `zeron-zgx` (worktree `apps/zgx/target/debug`, built 14:48 on d91cefe5c plus the other lanes' working tree) with `ZERON_ZGX_MIGRATE=1`, on a fresh root `target/zgx-dev75-m7` (engine data + HOME), mock, dead edge, labelled "Zeron Beta Dev 75". Launcher: `scratchpad/bin/m7-launch.sh` (run-zgx-dev.sh's env with the debug binary and the switch).
- Seeded `data/ui-settings.json` with the spec's nine keys. Log: `migration: carried 9 settings and 0 drafts from .../ui-settings.json`.
- On their pages (`mac-I2/m7-{General,Chat,Appearance,Notifications,Files,Appshots}.png` plus the tree): General's Session switcher shows 12h; Chat's Send messages with ⌘↩ and Follow-up Steer; Appearance's Conversation width slider 736 pt; Notifications' Task completed sound off; Files' Autosave on; Appshots' Destination Last session. Reduce motion and pause in background read from state (`ds/motion.luau::motion_reduce = true`, `motion_pause_background = true`); their switches sit behind Appearance's "Glass, backgrounds, motion and math" entry, not shot.
- Then changed Follow-up to Queue (`settings_follow_up` set through the driver), quit, relaunched with the switch still on: no migration line (the marker `migrated-from-zeron.json` holds it to once), Follow-up stays `queue`, the carried ones stay (send `mod_enter`, switcher `12h`, width 736).
- Not done: the change was made through the driver's state set, not by clicking the dropdown.

- Beta path, read rather than run: `main.rs:520` runs `carried_settings::carry` on every launch of a `Build::Beta`. It goes through `carry_with` (`carried_settings.rs:272`), the same `carried()` table the migrate path uses (`migration.rs:788`), with `held` = "the state file exists". So a value changed in the app is never written over, and nothing is carried twice. The Rust tests `carried_settings` + `migration` pass 25/25.
- Could a beta Dev be run in isolation? A `--features beta` build starts no engine. It attaches to `ZERON_IPC_PORT` / `ZERON_DATA_DIR` (else 27654 and ~/.zeron, per `engine/manager.rs:4-6`), and it ignores the smoke switches and its arguments (`dev.rs`). Setting HOME, ZERON_IPC_PORT and ZERON_DATA_DIR to a hand-started Dev engine should isolate it, but I have not verified that. The sanctioned way is `zgx-lab.sh` / `target/zgx-lab`, which the common brief puts off limits. That is what blocks a Beta-path run.

## Token values behind the glyphs (zgx theme JSON vs gpui `crates/theme/src/builtins.rs` Zeron seeds)

| token | zgx dark | gpui dark | zgx light | gpui light |
|---|---|---|---|---|
| text.secondary / muted | #ededef at 0.6 (about 148 on the page) | #a3a3a3 (163) | #1b1b1d at 0.64 (about 108) | #62626a |
| text.tertiary / faint | #ededef at 0.42 (about 108) | #85858a (133) | #1b1b1d at 0.45 (about 150) | #797981 (121) |
| accent | #9277b0 | #8b7cf6 | #7a55c4 | #5b43e8 (zgx's dusk violet is a commented choice) |
| success | #34d399 | #34d399 | #12805c (zgx-light base, not set by zeron-light) | #15803d |
| danger | #f87171 | #f87171 | #d92d20 (zgx-light base) | #dc2626 |

Each glyph draws its token exactly: the device check sampled 52,211,153 = #34d399. So the spots I did not shoot will differ from gpui by these token values and nothing else. The tertiary glyphs (html globes, gallery placeholders) read darker than gpui in dark and lighter in light. That is the same gap lane G measured on text, and it is a theme matter, not a caller one.

## Dev state left

- Dev 75 (`target/zgx-dev75` data): appearance set to light (was system), device hub enabled, task "Fix the login redirect 1" marked done.
- Dev 83 (`target/macos-dev83` data): theme light, one mock chat "hi", two tasks added (one done), device hub enabled (it installed expo-device-hub under its data).

## Left behind

- Folders: `target/zgx-dev75-m7` (M7 Dev root), `target/zgx-dev75` and `target/macos-dev83` (now with an installed expo device hub in Dev 83's data from enabling the device hub), scratchpad `i2-ui-nofix`, `i2-nofix-root`, `bin/`. Not removed (dcg).
- Dev 75 and Dev 83 quit; Dev 83's engine stopped by pid.
- `apps/zgx/target/release/zeron-zgx` and `apps/zgx/target/debug/zeron-zgx` rebuilt from the shared working tree (other lanes' uncommitted edits included).

## Commits

- 796b5e468 rail `placing` + transcript passes its resize window, with the Rust test.
- d91cefe5c added a scrolled-up pass to the test.
- 36ce10d2a removed that pass (it never failed), kept the at-once width change at the end, and dropped the added comments.

Files touched: `apps/zgx/ui/ds/rail.luau`, `apps/zgx/ui/ds/transcript.luau`, `apps/zgx/src/transcript_kinds_tests.rs`. No v2 copies, no locales, no zgx fork change.
