---
name: zeron-shell-settings-allowlist
description: "SUPERSEDED 2026-10-03: sync_independent_settings allowlist is gone; Shell now three-way merges via UiSettings::merge_changes, whose exhaustive field list must name every new UiSettings field"
metadata:
  node_type: memory
  type: project
  originSessionId: a1f187a3-db9b-4f45-a241-97ed9d299c99
  modified: 2026-10-03T08:54:17.621Z
---

Until 2026-10-03 `Shell::schedule_save` republished its boot-time `UiSettings` copy and a
per-field allowlist (`sync_independent_settings`) refreshed fields written elsewhere; a missing
field reverted on resize (frost fix 55431afc, test
`shell_save_keeps_settings_written_outside_the_shell`).

The v0.2.102 merge (9fb73e37, local main) adopted upstream's durable fix: `Shell::pull_settings`
calls `UiSettings::merge_changes(base, edited, current)` in crates/ui/src/settings.rs, where only
fields the Shell changed since its base win. The macro destructures `Self` exhaustively, so a new
UiSettings field does not compile until it is added to the `merge!` list.

**How to apply:** adding a UiSettings field means adding it to the `merge!` list; the revert-on-resize
class should not recur. See [[zeron-upstream-integration-v02102]], [[zeron-frost-dim-backdrop]].
