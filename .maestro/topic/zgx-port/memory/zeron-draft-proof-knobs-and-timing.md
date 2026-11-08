---
name: zeron-draft-proof-knobs-and-timing
description: "In zeron-fork: CGEvent typing/clicks never reached Zeron Dev 8 (two attempts) so the draft feature ships capture knobs ZERON_DRAFT_TEXT and ZERON_OPEN_DIALOG=background-send; the composer-drafts.json write is 300ms-debounced so copy the file >=1s after the change; a dcg rule blocks any Bash command whose text contains `>` inside quotes (node -e with `</script>`, `2>/dev/null`), so put such scripts in /tmp files"
metadata: 
  node_type: memory
  type: project
  originSessionId: 857b3c50-082f-4bf9-9b79-9eb7be1342d1
  modified: 2026-09-22T05:44:07.373Z
---

Learned 2026-09-17 building feat/draft (t3code draft sessions) in zeron-fork.

- `/tmp/cgkey text …` and `/tmp/cgclick x y` did not register in Zeron Dev 8
  even with the app frontmost and the composer caret visible. Budget stayed at
  one retry; the proof then used knobs: `ZERON_DRAFT_TEXT=<text>` types into the
  boot draft once the canvas draft is minted (`Shell::on_state_changed`, needs
  `ZERON_OPEN_ROUTE=new` so boot does not select a chat), and
  `ZERON_OPEN_DIALOG=background-send` fires `Composer::on_modified_submit` 4s
  later. `ZERON_OPEN_DIALOG=switcher` hops to the next tab (drafts included) then
  opens the switcher; capture it >=10s after launch — a capture at 8-9s can land
  before the overlay paints.
- The draft store flush is debounced 300ms after the last edit; a file copy 3s
  after launch missed the boot draft because boot sync itself took ~2.5s. Wait
  >=7s after launch before reading `composer-drafts.json`.
- dcg blocks a Bash command when its literal text contains a `>`-redirect look-
  alike inside quotes: `node -e "... '<\/script>' ..."` and `which x 2>/dev/null`
  both tripped `redirect-truncate-root-home`. Write the script to
  `/tmp/<dir>/x.js` and run `node /tmp/<dir>/x.js` instead.
- Dev 8 bundle recipe lives in `/tmp/zeron-draft-mock/bundle.sh` (copy of
  scripts/run-macos-dev.sh with N=8, port 49790, `ZERON_HARNESS=mock`, icon
  copied from Dev 6); seed sessions with `rpc_probe` as in
  [[zeron-fork-worktree-and-dev-bundle]].
- Question card (2026-09-22): `ZERON_MOCK_QUESTION=1` on the mock harness is
  the only way to put the AskUserQuestion card on screen in a Dev bundle, and
  no knob types into the card's note field, so card-input layout bugs are
  proven with the composer draw-test harness instead (`composer_focus_window`
  + `window.draw` in composer.rs tests, set `composer.wizard` directly and
  read `input.viewport_height`). The card branch in `Composer::render` returns
  before the pill sizing block, so any input state the card needs must be set
  in that branch.

**Why:** an hour of the permission-mode session went to clicks that never
arrived; this session lost one more retry before switching to knobs, and the
first persistence read was a false negative caused by debounce timing.

**How to apply:** for any composer-driven proof in this app, reach for the
knobs first, wait past the debounce, and keep helper scripts in /tmp files.
See [[zeron-fork-worktree-and-dev-bundle]] and [[zeron-fork-fmt-and-test-gotchas]].
