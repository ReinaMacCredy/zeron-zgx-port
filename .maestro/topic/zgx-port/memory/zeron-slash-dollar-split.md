---
name: zeron-slash-dollar-split
description: "/ = built-in commands, $ = skill mentions (commit c2dbf98a on local main, 2026-09-22, not pushed): Claude's builtin:true flag also covers bundled skills; ZERON_DRAFT_TEXT popup proofs need a pinned harness in composer-defaults.json; Codex $name text path unverified"
metadata: 
  node_type: memory
  type: project
  originSessionId: 00bda2f2-4ed1-416c-b541-6427cef3b313
  modified: 2026-09-22T06:14:14.577Z
---

Built 2026-09-22 on local `main` at c2dbf98a (not pushed). Design mock at
`docs/research/slash-dollar-split/demo.html` (untracked, like every mock).

- `SlashCommand.kind: BuiltIn | Skill` (proto, serde default BuiltIn). Claude
  Code classifies by the initialize response's `builtin: true`, and that flag
  covers the CLI's BUNDLED skills too (`code-review`, `simplify`, `dataviz`,
  `claude-api`, `loop`, `run`, `verify`, `debug`, `schedule`,
  `security-review`): they list under `/`, only user/plugin SKILL.md entries
  list under `$`. Reina has not ruled on that; reversible in
  `parse_initialize_commands` (claude/mod.rs).
- Wire rewrite `$name` -> `/name` lives in `zeron_harness::skill_mentions_as_slash`
  (Claude + ACP drivers, known skill names only). Codex keeps `$name` as text;
  whether codex 0.154's app-server text path loads the skill is UNVERIFIED
  (binary has `UserInput::Skill{name,path}` as the driver-only fallback).
- Proof knob gotcha: `ZERON_DRAFT_TEXT='... $maes'` on a fresh Dev bundle
  lands on "This agent has no skills" because the boot draft seeds before the
  catalog resolves a harness (no fetch, no retry until the next keystroke).
  Pin `"harness": "claude-code"` in `<data>/composer-defaults.json` first;
  then the `$` popup fills from the real `ListCommands` (45 skills / 50
  built-ins on this Mac).
- Mid-sentence `/skill` on Claude Code does invoke the Skill tool (proven
  with one `claude -p --model haiku` turn, $0.09).

**Why:** two launches were lost to the empty-state race, and the bundled-skill
classification is the one product-visible surprise of the feature.

**How to apply:** when touching the popup or its proofs, pin the harness in
composer-defaults.json before launching; when Reina asks why `$code-review`
finds nothing, point at the builtin flag. Related:
[[zeron-draft-proof-knobs-and-timing]], [[zeron-fork-worktree-and-dev-bundle]].
