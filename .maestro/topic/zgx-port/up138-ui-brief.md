# Sub-brief: up138 merge, apps/zgx UI outside the composer

Rules: `.maestro/topic/zgx-port/BRIEF-COMMON.md` (read in full). Locked choices: `.maestro/topic/zgx-port/DECISIONS.md` (read in full). Parent brief: `.maestro/topic/zgx-port/up138-brief.md` (read; the composer, project picker and deck parts are the parent's, not yours).

Worktree: `/Users/reinamaccredy/Code/zeron-fork/.maestro/worktree/up138` (branch `up138`). A `git merge --no-ff --no-commit origin/main` (upstream v0.2.138, `accccc852`, merge base `cb5f813bb`) is IN PROGRESS. Other agents work in the same worktree: one on root `crates/**` etc., one on `apps/zgx/src/**` + `apps/zgx/Cargo.*`, and the parent on the composer files listed under "Not yours".

## Owned paths (conflicted files to resolve)
Under `apps/zgx/ui/`: `account/sessions.luau`, `chat_fixture.luau`, `ds/dropdown.luau`, `ds/init.luau`, `ds/look.luau`, `ds/sidebar.luau`, `locales/en.json`, `locales/zh-Hans.json`, `screens/chat/asks.luau`, `screens/chat/find.luau`, `screens/chat/session.luau`, `screens/chat/shared.luau`, `screens/chat/store.luau`, `screens/panel/init.luau`, `screens/settings/init.luau`, `screens/shell/init.luau`, `screens/shell/keys.luau`, `screens/shell/page.luau`, `screens/shell/session_tabs.luau`, `screens/shell/sidebar.luau`, `tests/chat_tasks.test.luau`, and the v2 copies `templates/zeron-v2/ds/sidebar.luau`, `templates/zeron-v2/screens/panel/init.luau`, `templates/zeron-v2/screens/shell/init.luau`. Also the top bar mount for the update stack (below), which may touch `screens/shell/top_bar.luau` / `ds/title_bar.luau`.

## Not yours
`ds/composer.luau`, `ds/composer_dock.luau`, `ds/composer_mentions.luau`, `ds/model_picker.luau`, `screens/chat/composer.luau`, `screens/chat/completions.luau`, `screens/chat/lane_tab.luau` and their v2 copies, `templates/zeron-v2/.base.json`, `screens/shell/add_project.luau`, `screens/chat/session_place.luau`. The parent is replacing our composer with upstream's and removing our project picker. Where one of your files calls into the composer or the project picker (e.g. `screens/shell/init.luau` mounting add_project, `shared.luau`/`store.luau` feeding the composer's queue, pills or deck), keep BOTH sides' code paths working as they are and list each such call site in your report; the parent rewires them after.

## Forbidden git operations
No `git commit`, `git merge --abort`, `git stash`, `git checkout`, `git reset`, `git add -A`/`.`/`-u`. Take a side with `git show main:<path> > <path>` or `git show origin/main:<path> > <path>`. `git add <path>` only for files you resolved.

## Policy
Normal integration: our features win where upstream did not touch the same behaviour; where both changed one thing, take upstream's unless it breaks a locked decision in DECISIONS.md, and name each such call. Usually a union. Notable upstream features to land intact: Activity (sidebar view of what needs you, `screens/shell/activity.luau`, Settings → Activity), waits/sleep/Woke, side chats parity (queue, steer, attachments, asks), the working ring rules, ⌘W closing the visible panel's tab wherever focus is (our rule stays too: a new chat's page never closes the window; only off the chats, e.g. Settings, does), Find changes, date picker. Our fork features to keep: everything (agent fan on tab/sidebar/Sidecar, sidebar inbox/sections, shell chrome A2/B2/C1, Sidecar, tasks, skills, etc.). The 6-pane split, Find, private text, plugins, templates, themes, members, zh-Hans stay.

### Update stack (part of your scope)
Upstream added an update button at the titlebar's right end (`screens/shell/updates.luau`, mounted from upstream's `screens/shell/init.luau` top bar; host `src/updates.rs` `updates::install`, already in the merged tree): a stack of provider icons, then a download arrow, before the right-panel toggle. Our shell chrome (A2, `screens/shell/top_bar.luau`) is locked; mount upstream's button in OUR top bar at the right end, immediately before the right-panel toggle, as upstream places it. Read upstream's code for reference (`git show origin/main:<path>`, or the read-only checkout `/Users/reinamaccredy/Code/zeron-fork/.maestro/worktree/upstream-zgx`). Check whether our `screens/engine/update.luau`, `screens/shell/update_prompt.luau` and Settings > Providers' per-agent Update / "Agent updates" notification setting now duplicate or conflict with it; keep ours working, and report what overlaps.

### Locales
`en.json`/`zh-Hans.json`: union of both sides' keys (where both changed one string, upstream's unless locked). Then `tools/i18n.py merge` from `apps/zgx/ui`'s parent as the tool expects, and undo its `"spend": { "title": ... }` reformat side effect. The parent will remove dead composer/project-picker keys later.

### v2 copies
Resolve each v2 copy the same way as its base file. Do not touch `.base.json`; do not bless (the parent blesses last).

## Checks
The zgx CLI: `/private/tmp/claude-501/-Users-reinamaccredy-Code-zeron-fork/e1e8f0cb-9248-4500-9fd3-98322f7a1570/scratchpad/zgx-cli/bin/zgx` (already rebuilt at the new zgx rev). From `apps/zgx`: `env -u ZERON_APP -u ZERON_DATA_DIR -u ZERON_EDGE_URL -u ZERON_IPC_PORT -u ZERON_MANAGED_ENGINE -u ZERON_ORIGIN -u ZERON_WORKOS_CLIENT_ID <zgx> test ui <name filter>` for the tests nearest your files (sidebar, activity, find, panel, shell, updates_button, session tabs, chat_tasks). The composer files may still hold conflict markers while you work, so suites that load the composer can fail for that reason: say so rather than fixing composer files. No full-suite run needed from you; no Dev launch needed.

## Report
Write `.maestro/topic/zgx-port/up138-ui-report.md`: per file, how resolved and each "both changed, took X" call; the update stack mount (where, what it reads, overlaps); the composer / project picker call sites you left for the parent; tests run and results. Return a short summary.
