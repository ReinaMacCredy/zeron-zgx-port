# Brief: Quick capture takes / commands, $ skills, @ mentions and pasted images

Refer to Reina by name or as they/them. Report to `.maestro/topic/zgx-port/quick-capture-report.md`, written as you go.

## Why

Reina, in the zgx app's Quick capture (the floating "Demo |" card: ↵ save, ⇧↵ notes, esc close, "To do · No project"): typing `/` gives no command menu, `$` no skill menu, and pasting an image does nothing. Today:
- zgx `apps/zgx/ui/screens/tasks/capture.luau` (135 lines) is a plain text field; test `ui/tests/quick_capture.test.luau`.
- gpui `crates/ui/src/shell/quick_capture.rs` has `@` task mentions (`with_mentions`, `qc::mentioned_dependencies`) but no `/`, `$` or images (`images: Vec::new()` in its create request).

So `@` is a port gap, and `/`, `$`, images are new in both. Reina wants them in zgx.

## What

- The capture's title (and notes) field uses the same editor pieces as the chat composer in zgx (`screens/chat/composer.luau`, `ds/composer.luau`, `ds/mention_tokens.luau`, the slash and skill pickers): `/` opens the commands menu, `$` the skills menu, `@` mentions (tasks, as gpui's capture does, plus whatever the composer's `@` offers if it fits a task), picked items show as the composer's tokens. Reuse, don't copy: if the pickers are tangled into the chat composer, lift the shared part so both use it.
- Paste (Cmd+V) or drop an image: it shows as a thumbnail chip under the text, removable; on save the images go with the task (the task create/update RPC's images field; check `crates/proto` and the engine's task store, and how gpui's Tasks page / task detail attaches images). If the engine side has no images on task create, add it there with the smallest change and say so.
- Keys stay: ↵ save, ⇧↵ notes, esc close (esc closes an open menu first). The footer hints stay accurate.
- What the saved task holds when it has a command/skill token: the text as the composer would send it (so assigning the task to an agent runs it the same way).

## Where and how

Other agents are working: one in the main checkout on What's New (`screens/shell/whats_new.luau` and visuals), one in worktree `chrome-parity`. Work in a worktree: `git worktree add .maestro/worktree/quick-capture -b quick-capture main`, `scripts/seed-worktree-target.sh` from it before any build, `CARGO_TARGET_DIR=$PWD/target`. Do not merge: the Lead does. zgx CLI: `/private/tmp/claude-501/-Users-reinamaccredy-Code-zeron-fork/e1e8f0cb-9248-4500-9fd3-98322f7a1570/scratchpad/zgx-cli-up/bin/zgx`. Strings in `en` and `zh-Hans`.

## Verify

- `zgx test ui` (main 1540/0, extend `quick_capture.test.luau`), `zgx lint ui` adds no finding in files you touch, host tests at the known reds (`fit_tests::a_window_resize_moves_everything_one_way`, `the_controls_slide_to_the_lights_place_in_full_screen_and_back`, `no_debugging_left_in_src`, `no_debugging_left_in_ui`, `a_reload_keeps_the_sidebar_and_settings_where_they_were_scrolled`; `a_thought_being_written_fades_its_words_in` flakes under load); engine/proto tests for anything you touch there; `cargo test -p zeron-ui --lib -- --test-threads=1` if shared crates change (main 2800/0).
- Proof on zgx Dev 76 (`zeron app launch --zgx --mock`, own `ZERON_DEV_ROOT`, never signed in): captures of the `/` menu, the `$` menu, `@`, a pasted image chip, and the saved task showing the image, light and dark, under `.maestro/topic/zgx-port/shots/quick-capture/`. Quit the Dev by pid.

## Rules

Mock only, never a real model. Never port 27654, never write under `~/.zeron`, never touch `/Applications` or pids 11702/11743, never drive Dev 60-63, 66, 68, 69, 72. Do not rustfmt `apps/zgx`; other Rust per file through stdin (`rustfmt --edition 2024 < f > f.tmp && mv f.tmp f`). No comments except a one-line why. The dcg guard blocks `rm -rf`, `git checkout <ref> -- <path>`, `mv` into `~/.Trash`. `unset ZERON_APP ZERON_DATA_DIR ZERON_EDGE_URL ZERON_IPC_PORT ZERON_MANAGED_ENGINE ZERON_ORIGIN ZERON_WORKOS_CLIENT_ID` before builds and tests. Commits in the style of `git log -5`, ending `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`. No push, no version bump. Keep disk above 10 GB.
