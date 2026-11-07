# Port the fork to zgx and clean debt: proposal (not approved)

Feature gap source: `.maestro/topic/integrate-v02136/zgx-inventory.md` (43 missing, 23 partial at v0.2.136).

## Measurements (main at a78222b52)

| What | Value |
|---|---|
| `crates/ui/src` | 453K lines; +237K / -31K against v0.2.136 |
| Engine, rpc, proto against v0.2.136 | +193K / -3K |
| `apps/zgx` | 50K Rust, 242K Luau |
| Only measured port: Usage | 1,347 gpui lines became 738 changed lines (356 Luau page) in about 40 min |

gpui size by feature: Settings 43.9K, Computer 23.4K, PR+Git 22.3K, Device 20.4K, Tasks 18.5K, Supervisor+Inbox 8.2K, Intros 5.2K, Triage 3.6K, HtmlRender 2.8K, Sidecar 2.6K, Voice 2.3K, Review 1.9K, Profiles 1.8K, QuickCapture 1.8K, Docs+WhatsNew 1.7K, Skills 1.1K.

## Upstream direction (inferred)

`d898f936e`: "zgx as a beta channel of Zeron.app", update channels, "the current app". Betas several times a day. Many open zgx PRs, including Windows. No statement that gpui will be retired; `gh issue list --search zgx` is empty.

## Phases

0. Foundations: Beta on real data (needs approval to install), where fork code lives (own files or a built-in plugin, spike), a driver-level proof tool for zgx (`zgx inspect`), catch up with upstream's zgx beta, shared-engine conflicts.
1. Daily chat: Answer and Working pills, profiles and chip, compaction and limit cards, tok/s and stats, secret card, delegate badge, plan card, rewind, continue in new thread, `/btw`, persisted drafts.
2. Tasks, Supervisor, Inbox.
3. Settings tree and Lab pages, Skills, Docs, What's New, Home widgets, Quick capture.
4. Native host: `html_render`, browser control, Computer, Device, Voice. Move host code out of `crates/ui` to a shared crate, do not copy it.
5. Cutover: settings and drafts migration, app identity, updater and release, then remove gpui after a period of real use.

PR and Git extend zgx's own plugins instead of porting the 22K lines.

## Debt: now, regardless of direction

- Disk writes unmeasured since `fold_pending` was removed (the 127 GB fix).
- Failures: `device_hub` (2), `registry::antigravity`, harness acp `all_acp_harnesses_use_project_scoped_session_command_updates`, harness claude `shared_skill_colliding_with_builtin_keeps_file_delivery`, mobile `whats_new_has_features`, `--all-features` examples build (duplicate `fixture_open_browser`). Recheck each first; this list comes from notes.
- Engine does not tell a client why a command was rejected.
- Shared-engine conflicts: notification toggles revert, registry agents hidden from gpui.
- Agent shells can read the full token (keychain decision).
- Stale docs, starting with `docs/PARITY.md`.
- 11 old branches, itemized before any deletion, with Reina's approval: `cleanup/capture-reuse-switch`, `cleanup/safe-cleanup`, `feat/mc-b`, `fix/btw-tab-and-ghost`, `perf/app-speed`, `perf/bench-base`, `proof/f8-probe`, 4 `worktree-agent-*`. Held and off limits: `feat/desktop-pet`, `feat/typography-scale`, `feat/wait-checkin`.
- `target/` at 94G.

## Debt: dies with gpui, do not touch

`shell.rs` (27K), `transcript.rs` (26K), `composer.rs` (21K), `pickers.rs` (16K).

## Open question

Is the end state replacing gpui, or two apps? Which features does Reina use daily?
