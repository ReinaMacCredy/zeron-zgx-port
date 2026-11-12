# VERIFY — zgx-port

One row per SPEC unit, its Scenario naming the unit id, and one row per anti-goal. A unit, live or perf cell is filled only with evidence, or `n/a: <reason>`, and the Commit cell stamps the row. `maestro bundle check zgx-port --final` lints the filled table.

| # | Scenario | unit | live | perf | Commit |
|---|----------|------|------|------|--------|
| 1 | U1: Merge upstream zeron/zgx into local main | merge of fda3c8a61; `cargo check` apps/zgx and `cargo check -p zeron` clean | Dev 60 mock chat end to end, shot `.maestro/topic/zgx-port/shots/u1-merge-chat.png` | n/a: no perf surface changed by the merge itself | d305d5817 |
| 2 | U2: Stop chat.rs dropping system rows and reply parts | `cargo test --bin zeron-zgx -- tool_details:: chat::tests` 45 passed, rerun by lead; `transcript_lines` Luau fixture | Dev 60: compaction, divider, notice, Claude rows, shot u2-notes-live.png. Fixture only: classifier, fork, handoff, input, secret (report u2-u3-report.md) | n/a: rows are static text. Ghost paint after scroll fixed at cc24d3229: 74598 changed pixels to 0, 3 runs, shot ghost-fixed.png; scroll work p95 9.76 ms against 10.26 ms before | 4ebecbde1 |
| 3 | U3: Withhold sensitive MCP input and name tool rows | `a_computer_row_never_carries_what_was_typed_or_copied` passes, fails on mutated redaction (delegate run) | Dev 60: secret in the doc, 0 matches in the tree with rows opened, shot u3-typed-row-open-live.png | n/a: no perf surface | 4ebecbde1 |
| 4 | U4: Measure inspect under load, then enable App API on Beta | verdict: not enabled, listening costs +8.1% instructions (spread 0.4% off, 1.3% on) and +9 MB; `.maestro/topic/zgx-port/u4-u5-report.md`; numbers rechecked by lead from `u4/results.jsonl`; a beta build serves no inspect, `zeron app list` shows it only on Dev | n/a: a beta-feature build was not run, the switch is not built. Measured on non-beta release with `--inspect`, per the report | off, listening: 23.96 G against 25.91 G instructions, 4 runs each, ranges apart; frame p95 19.88 ms against 19.56 ms; CPU s ranges overlap (8.80 and 9.76); raw in `u4/` | n/a: no tracked file changed |
| 5 | U5: Prove Full access self drive on a real chat | 4 cases, condition in shared client `crates/mcp/src/ui_driver.rs`; `.maestro/topic/zgx-port/u4/u5/gpui-real-chat-transcript.txt`, `zgx-dev-matrix.txt` | Real Haiku chat on gpui Dev 74: Full named clicks (route inbox), Full unnamed, Ask named, Ask unnamed refused. zgx Dev 73: same 4 through `zeron mcp` in a chat environment, not a real chat, because a zgx Dev engine has no Claude login and its chat cannot see its app; that fix is in U8 | n/a: no perf surface | n/a: live test of 263a9bb18, no commit |
| 6 | U6: Wallpaper as a plugin, spike with numbers | verdict: wallpaper goes in core, plugin API cannot read a remembered folder; `.maestro/topic/zgx-port/u6-report.md` | Dev 61: plugin loads, Cmd+U shuffles with cooldown. `ui.open_files` picks never run live | 33 runs at two sizes: built-in and plugin match on sidebar and zoom frames, idle 0 frames for both; picture swap CPU p95 0.4 to 1.1 ms higher for the plugin; raw in `.maestro/topic/zgx-port/u6/` | n/a: spike, plugin folder not committed |
| 7 | U7: Template reach for the frame, spike | verdict: core for rail, tab strip, sidebar; `.maestro/topic/zgx-port/u7-report.md`; commit counts rechecked by lead | Dev 62 preview plus an isolated Keep lab, the Keep click simulated, shots u7-00 to u7-12 | n/a: spike, no shipped code | n/a: no commit, nothing tracked changed |
| 8 | U8: Debt that blocks the port | report `.maestro/topic/zgx-port/u8-report.md`; proto computer 110, doc lib 195, mcp `ui_driver` 17, engine js 30, engine rpc 51, device_hub 128, ui settings 230 (first-save test fails with the old init, rerun by lead), acp 89, claude 50; `--all-features --examples` builds | Dev 60, 61 together: `HOME` isolated, zoom and collapse do not cross, real folders digest unchanged; refused-socket list; rejected command reason on the composer line, retry clears; typed text 0 in doc and tree against a base control; run journal still holds it (owner decision) | disk: settled about 0 B/min; streaming 1.7-20 MB/min on small docs, scales with doc size (`u8/lab/item9*.jsonl`); `command_rejections` reads fields, no prompt copy per frame | ed4155313 f233352fb 187555a88 8c554827e ad907609c bd904bb48 |
| 9 | U9: Phase 1 app rail | `zgx test ui` 864 passed, 2 failed (both red at cb5f813bb); host 558 passed, 6 failed (5 red at cb5f813bb, `zeron_v2` blessed by lead, then green); restart removal fails the moved test | Dev 60 and 73 mock: rail through collapse and Settings, side-by-side with gpui Dark and Light (`shots/u9-*`, `u9b-rail.png`); 806 minimum not exercised on a real window; v2 not driven live | idle 0 frames over 10 s; collapse and open no regression (`u9-frames-*.json`) | d0ba0f8dc |
| 10 | U10: Phase 1 frame, glass, wallpaper surfaces | UI 880 passed 2 failed, host 561 passed 5 failed, all on the known red list; falsified report u10-report.md; hero line falsified at 887 high | Dev 60 with her look, Reina saw it; milky card fixed from her report, card 14 vs gpui 13 | idle 0 frames; New chat 6 opens paint max 1 to 13 ms, 1 to 5 late of 18 to 37 | 56534fdc6 |
| 11 | U11: Phase 1 title bar, chat tabs, navigation | UI 922 passed 2 failed, host 565 passed 5 failed, all on the known red list; v2 in step; 15-finding review fixed, u11-report.md | Dev 60 with Reina's look: close, Back, Forward, held Ctrl+Tab driven by lead, idle 0 frames; Reina tried it, 12 pt title and no art over Settings fixed from that; real trackpad not driven | PASS, 12 Usage A rows left per report | 63efb40da |
| 12 | U12: Phase 1 sidebar | | | | |
| 13 | U13: Phase 1 new project picker | | | | |
| 14 | U14: Phase 1 Sidecar and split recheck | | | | |
| 15 | U15: 2a composer and controls | | | | |
| 16 | U16: 2b footer, tok/s, statistics | | | | |
| 17 | U17: 2c pills and tray | | | | |
| 18 | U18: 2d model picker | | | | |
| 19 | U19: 2e agent profiles | | | | |
| 20 | U20: 2f compaction and context | | | | |
| 21 | U21: 2g threads and sub-agents | | | | |
| 22 | U22: 2h annotations | | | | |
| 23 | U23: 2i html_render and preview | | | | |
| 24 | U24: 2j rest of transcript | | | | |
| 25 | U25: Phase 3 tools | | | | |
| 26 | U26: Phase 4 Inbox, trimmed Tasks | | | | |
| 27 | U27: Phase 5 remaining pages | | | | |
| 28 | U28: Phase 6 Device and Voice | | | | |
| 29 | U29: Phase 7 cutover preparation | | | | |
| 30 | Anti-goal: no push, tag, bump, release, gpui removal | | | | |
| 31 | Anti-goal: proofs stay off 27654, ~/.zeron, Beta 38436, target/package-beta | | | | |
| 32 | Anti-goal: gpui giant files not split | | | | |
| 33 | Anti-goal: Mission Control not ported as is; zgx base animation fixes deferred | | | | |
| 34 | Anti-goal: zgx's own strengths kept | | | | |
