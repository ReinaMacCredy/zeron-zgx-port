# Batch 2026-11-13 03:05 (Reina's list, zgx app)

Uploads dir: /Users/reinamaccredy/.zeron/orgs/org_01M5DGYF13K9KSQ4AGKV1ADY62/user_01M5DGXNKRCS6E2XTKYC097Q7H/uploads/
- 85f91c9a-Screenshot_2026-11-13_at_02.42.19.png  transcript row "Wrote record-arrival.sh +23" (item 1)
- f121624c-Screenshot_2026-11-13_at_02.44.55.png  file tree panel (items 2, 10)
- fa2a77fa-CleanShot_2026-11-13_at_02.47.52.mp4  video 1: Tasks List/Kanban + task card motion (item 4)
- 0f00f182-CleanShot_2026-11-13_at_02.51.12.mp4  video 2: composer caret after tab switch + swipe back (item 5)
- 43edc60f-Screenshot_2026-11-13_at_02.52.21.png  `/focus` command chip in composer (item 6)
- 8dfaf64b-Screenshot_2026-11-13_at_02.52.35.png  `$Stageshow` skill chip (item 6)
- 1054bc4d-Screenshot_2026-11-13_at_02.53.48.png  Settings > Tools page (item 7)
- 48e43784-Screenshot_2026-11-13_at_02.58.41.png  file panel + editor (item 10)
- 3e2f03f1 / 02423aba (03.00.23 / 03.00.57)       composer footer: "Opus 5.5 High" + two rings (items 11, 13)
- 5b42883f-Screenshot_2026-11-13_at_03.04.37.png  long composer draft (item 14)

## Items (Reina's words, then reading)
1. "port thiếu cái live nó loc á kiểu edit dòng nào thì nó show luôn" - an edit/write tool row shows the lines being written live (gpui's live diff on the edit row). Lane D.
2. "update icon dùng material icons" - file/folder icons (file tree, file chips) use Material icons as gpui does; confirm against gpui. Lane D.
3. "khi copy dài quá thì dồn thành attachment selected text trong composer" - a long paste becomes a pasted-text attachment chip (gpui). Lane A.
4. Video 1: List->Kanban switch ghosts and judders; opening a task, the card's close leaves residue; should slide in/out. Lane B.
5. Video 2: caret in composer, open another tab, swipe back: caret jumps, composer glitches. Lane A.
6. `$Stageshow` skill chip and `/focus` command chip icons not vertically aligned when rendered. Lane A.
7. Settings > Tools page: many misalignments. Lane D.
8. Appshot + quicktab don't work. Lane C.
9. Ctrl+Tab cycle switcher (gpui) missing; gpui drag-to-split / drag into composer missing. Lane C.
10. File tree panel resizable by drag like the sidebar. Lane C.
11. Composer footer missing cache cold/expiry time (gpui session stats chip with cache TTL). Lane A.
12. Long-context toggle forgets last stop: picked 600k, toggle off/on returns to 1M. Lane A.
13. DESIGN (Lead + Reina): the two rings in the composer footer, redesign.
14. DESIGN (Lead + Reina): collapse button for a long composer draft.
15. DESIGN (Lead + Reina): move the whole composer draft (text + images + attachments) to a new thread.

Process: design items with Reina (mockups); lanes A-D as sub-agents in worktrees, targeted tests only; Lead merges all and runs the full suites once.
Reports: lane-<x>-report.md in this folder.
Still open from before: installed /Applications app lacks 279cc5610 and everything after; repackage + swap only with Reina's go.

## Added 03:40 (Reina)
16. html picks: RPB + RQB + RFA (DECISIONS). Build queued (new lane) until lanes A and G merge (shared composer files) and disk allows.
17. DESIGN: "Beside this thread" redesign + logic (beside-thread-mockup.html, A status groups / B tabs). Awaiting pick.
18. Home panel (gpui Needs you / Running / Recent cards + widgets grid) MISSING in zgx (SURFACE-CHECKLIST "Usage C, left"; only the Home widgets switch exists). Port queued as a new lane when disk allows (28G free at 03:45).
19. Tool row file badge with file-type icon (gpui file_icons well): sent to lane D.

## Progress 04:xx
- lane-b merged d0a59c922 (ff), worktree removed. lane-c merged b82ce4a51, worktree removed. Lane C: appshot/quick capture fix needs repackage+swap (hardened runtime never smoke-tested; test the package before swap); Ctrl+Tab cause of Reina report unproven; old sidebar-order fallback kept in screens/shell/init.luau.
- lane-h (Home panel port, Dev 89) started.
- session_tabs.luau touched by lane-c (merged) and lane-e: expect a conflict when merging lane-e.
- lane-d merged a432fe6be, worktree removed. Rust touched (src/chat.rs, src/tool_details.rs): cargo build --bin zeron-zgx deferred to the final suite (disk 16G). Lane D open: edit rows fold with their group when the agent moves to text, not when the turn settles (keeping them open needs a group-behaviour change; Reina to rule).
- lane-g merged 38caf3c48 (.base.json conflict: kept HEAD tokens hash + lane-g composer hash; re-bless in final suite). lane-e merged 281a964ee (session_tabs test conflict: kept both tests, both pass). lane-e needs a new engine (crates/doc + proto). Confirm at acceptance: native-only tab shows brand mark not spinner and no roster from tab/row; BTB tab holds while chat open.
- Remaining: lane-a, lane-f, lane-h. Picks lane (RPB+RQB+RFA) waits on lane-a.

- Lane F merged (squash) 2bdee64e6: inline html page scroll chain, zgx rev 9542cc621 (fork pushed by the lane). pages: 11/11. Hand check pending: real trackpad over a fitting page and a capped tall page. Dev server (url) pages still trap scroll. Lanes A and H must take the zgx rev bump when they merge (Cargo.toml/lock conflict likely).

- Lane A merged 759221a2e (rev conflict taken to eac1fcf2a, which contains 9542cc621). Targeted UI: paste 15, composer 88, pages 11, draft 55, chip 47, context 9 all pass. Open: item 3 sent-chip click and composer chip-to-text not wired; item 6 icon 0.5-1pt design call; 13A reverses U27d stats chip removal (confirm). ~13 GB in ~/.Trash/i5-scratch-target. Next: picks lane (RPB+RQB+RFA).
