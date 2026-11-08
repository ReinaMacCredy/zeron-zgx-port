# U20: compaction and context (cloud, Linux)

The base was HEAD 323d209, with U18 and U19 already committed. I committed nothing. While the suites ran, a work-in-progress snapshot, 71a0ad6 "zgx: compaction and context, work in progress (U20, cloud)", appeared on the branch. It was not mine; I take it to be the Lead's, as with U19's d906c49. One later fix sits uncommitted on top of it: `ds/compaction.luau`, where a classifier row with no record keeps its own words. Reina's rows are in `SURFACE-CHECKLIST.md`, and their verdict cells are updated.

## What changed, by feature

### Host (`apps/zgx/src/chat.rs`, `settings.rs`)
- **Row shape.** Engine entries now become typed rows:
  - A classifier entry's row carries `decision`: `verdict`, `said`, `by`, `ms`, `context`, `input`, `reply`, `stage2`, `tokens_in/out`, `reason`, `mark`, `agent`, `model`. Codes are used instead of words so zh-Hans can word them. An unknown verdict reads as no answer, as serde `other` does.
  - A compaction entry's row carries `kept`: `pre`, `post`, `ms`, `summary`, the carried body, and `turns`. The carried body and the turn count match gpui's `carried_body` and `carried_turns`.
- **`merge_compaction_rows`.** This is gpui's merge. A compaction folds into the decision just before it, skipping the messages sent in between. It runs on each publish.
- **Session fields:**
  - `compaction_wait`: built from gpui's `zeron_proto::transcript::CompactionWait::of`. The engine's `compacting`, `classifying` and `compactPlan` feed it, and the boundary comes from the last non-user entry. It gives the phase, agent and model, tag, tokens, and the row that shows it. It also gives `usual`, the median of this chat's compaction times.
  - `compact_blocked`: compacting, running, or the agent's own words.
  - `resume`: from `zeron_proto::compaction::resume_compaction_due`, gated by `compact_blocked`.
  - `compact_plan`: from `stats_view::CompactSection` plus the copy plan.
- **`/context` rows.** A `/context` Claude command row carries `context`, built from `claude_cards::parse_context`.
- **`ENGINE_METHODS`.** Added `GetCompactionSettings`, `SetCompactionSettings`, `GetToolSettings` and `SetToolSettings`.
- **Rust tests:**
  - `a_compaction_s_rows_carry_their_records_and_fold_into_the_decision_before_them` (falsified: merge made to not skip user rows).
  - `a_chat_says_which_compaction_it_waits_on_and_when_it_offers_to_resume_with_less` (falsified: resume gate removed, "never while compacting" fails).
  - `a_context_answer_becomes_the_card_s_bar_and_legend`.

### Transcript (`ds/compaction.luau` new, `ds/transcript.luau`, `screens/chat/session.luau`, `find.luau`)
- **`Divider`** draws a classifier or compaction row with gpui's words:
  - Compacted, with pre → post and duration.
  - Compacted in the background, with Swapped in and N turns as text.
  - Not compacted, with "context kept", or with "the classifier gave no answer".
  - Classifier, with the tokens and seconds.
  - Compacting, with tag, tokens and "usually ~N" while its own row is live.
  - Durations use gpui's `format_elapsed` ("1m 5s").
  - Tag colours follow gpui's `verdict_tag`.
- **`Wait`** replaces the working trailer, either in the prompt's waiting line or after the last row. It shows Queued (still, no clock), Checking or Checking the agent's note (agent mark and model chip), and Compacting (tag, tokens, usual).
- **Open panel.** It holds:
  - WHAT THE AGENT KEPT: the summary, or "Nothing carried…".
  - CLASSIFIER: Decision with "(said …)", Reason, Decided by, Context, Tokens.
  - "What the classifier saw": the input, then Reply, or the two looks side by side.
  - Click, Enter and Space toggle it. Its open state is kept per row, so a click elsewhere never folds it.
- **Motion:**
  - The rules sweep the accent: a 1400 ms loop drawn at 30 fps, only while a phase runs and only while visible.
  - On settle the rules fill green for 320 ms, then fade over 400 ms.
  - The icon crossfades in 200 ms, and the words roll.
  - A running phase's clock ticks once a second. `Compaction.clocks` counts the running clocks for tests.
- **Find** searches a divider by its settled words.
- **`/context` card** (`ds/compaction_context.luau`): header with the pill, the bar, the scale caption, the legend (Autocompact buffer, Free), the tip and the note. Actions are Compact now and Context settings (opens Settings > Compaction).

### Composer (`ds/composer.luau`, `ds/context_usage.luau`, `screens/chat/composer.luau` and its v2 copy)
- **Compacting chip.** Rolling words above the composer: "Checking whether to compact", "Checking the agent's note", or "Compacting".
- **Resume card.** "Resume with less context" with Compact and Keep full history. Keep holds for the pair (chat, lastMessageAt), as gpui does.
- **Ring card:**
  - The plan's section: heading and note, then a Prompt cache row ticking 1 s while the card shows, then the plan's rows.
  - "Idle for X; the prompt cache has expired."
  - The Compact context button, dimmed, with its reason under it.
- **Ring.** A plan dot, and the ring is accent with a plan and busy (`$zeron.status.working`) while compacting.
- **Copy chip** in the footer: "Compacting a copy · m:ss" (1 s clock only while running), then "Copy ready · …".

### Settings > Compaction (`screens/settings/compaction.luau`, listed under Devices beside Agent profiles)
- It has gpui's Agents > Compaction rows:
  - Compact idle chats before the cache expires.
  - Idle threshold: 100K, 150K or 200K.
  - Let agents compact themselves: the `compact` tool's switch.
  - In tasks.
  - Check from or Remind at, following `mode`: Off, 100K, 150K or 200K.
- A load error shows a Callout with Retry. A refused save is put back, with its words under the rows.
- gpui's Lab half (compact ahead, classifier source and model, Jev key) is not built.

### Strings
- en and zh-Hans under `ds.compaction.*` and `settings.compaction.*`, merged with `tools/i18n.py`. The `spend` reformat was undone each time.

## Proof

- **Luau, `tests/chat_compaction.test.luau`** (13 tests, all `compaction: …`):
  - The words of each outcome. Tokens only: no `$` in the tree.
  - The wait through each phase, replacing "Sending…". The clock count is 1 while live and 0 queued or settled (falsified: a ticking queued wait fails).
  - The queued divider stays whole: its label is centred with ≥24 of rule each side, at 1100 and 560 wide (falsified: dropping the right rule fails).
  - A decision compacting on its own row, then Compacted.
  - Panel open and close by click and Enter; a click in the composer keeps it.
  - A plain divider's panel.
  - The reading place and the composer don't move through queued → checking → compacting → compacted while scrolled up.
  - Chip, resume card (falsified: Keep ignoring `at` fails), ring card, Find, `/context` card, copy chip.
- **Luau, `tests/settings_compaction.test.luau`** (3 tests, `compaction settings: …`): rows and values, writes to both RPCs and read back, refused change.
- **Linux Dev** (Xvfb, software-rendered; these numbers are not the Mac's). Mock with `ZERON_MOCK_COMPACT=claude ZERON_MOCK_COMPACT_MS=8000 ZERON_MOCK_CONTEXT=212000`:
  - `/compact`: chip "Compacting", wait row "Compacting · Ns" ticking, then the real engine entry "Compacted · 212.0k → 69.0k · 8s".
  - Settings > Compaction read the real engine. Check from 100K landed in `data/harness-prefs.json`.
  - The next messages ran the real mock classifier. Its one-shot fails, giving "Not compacted · No answer · 212.0k · the classifier gave no answer", and its panel showed Mock · First look · 0.1s and Reply.
  - Frames: 0 over 10 s idle before, 0 after the compaction, and 0 with the panel open.
  - During a live compaction: 188 frames in 4 s (median 17 ms). That is the 30 fps sweep plus the clock's digit roll each second; the costliest node was the label at 0.48 ms.
  - Nothing to compare at the previous commit: there was no row there.
  - Dev quit after the run.
- **Mock limits.** These phases come from Luau fixtures, not the engine mock:
  - Queued (agent compaction): the mock has no agent `compact` call.
  - Checking: real, but too brief to catch.
  - Same task, carry or new with their compaction, and the background copy (Swapped in): the mock classifier never answers.
  - The resume card: needs a claude-code chat idle 70 minutes.
- No `crates/**` change was made.

## Suite comparison (Linux baseline in NOTES.md)

`/tmp/cloud/full.sh u20`, run after the last Rust edit. One Luau edit came after it, the fallback words for a classifier row with no record; the reds it touched were rerun alone.

- **UI: 1184 passed, 15 failed.** Five reds are new against `base-ui.reds`. None stands:
  - `every host-written row and reply line draws its words` (transcript_lines): a real red from U20. A classifier row with no record now draws through the divider. Fixed: such a row keeps its own words, as an older engine's would. Passes alone, and the 17 compaction tests pass with it.
  - Three `session_tabs` tests and `permission rows are Zeron's own plugins' alone` (plugin_settings): "script exceeded its time budget" at mount, under the full suite's load. Each passes alone, per the NOTES flake rule.
  - Six baseline reds passed this run (appearance_frame x5, `a model's name rolls into place`): the known flakes.
- **Host: 595 passed, 13 failed.** One is new: `plugins::official::tests::zeron_v2_is_in_step_with_the_default`. It is expected, because the v2 copy `templates/zeron-v2/screens/chat/composer.luau` changed. The Lead runs `ZERON_V2_BLESS=1`. All the other reds are on the baseline list.

## Rows left

- `/context`: the groups' folds, card chrome (Copy as Markdown, Raw), and Manage tools are left. zgx has no Settings > Tools, so Manage tools has nowhere to go. Context settings opens Settings > Compaction where gpui opens General.
- Picker "Card keys: Left/Right walk the stops, Enter flips long context": MISSING. The slider has `keys = false` in `ds/model_picker.luau`, which is U18's file.
- "Warning line under a choice in the nested list": left unverified as it stands.
- Settings Lab rows (compact ahead, classifier source and model, Jev key): not U20's section.
- The model in "Decided by" is the raw id; gpui shows the catalog's label.
- The `/context` card's Compact now and the ring's Compact context, when refused, say nothing. The typed `/compact` keeps U15's refusal row.

## Defaults for Reina's acceptance

- Settings > Compaction sits under Devices, after Agent profiles. zgx has no Agents heading.
- Context settings on the `/context` card opens Settings > Compaction (gpui: General).
- The copy chip stands just before the ring (gpui: after the stats chip).
- The live sweep is drawn at 30 fps. gpui pulses every frame.
- The panel open state is kept per row for the window's life and survives a reload.

## Mac proof list

- **U20-M1: side by side with gpui Dev 72** on the same mock (`ZERON_MOCK_COMPACT=claude`, `ZERON_MOCK_COMPACT_MS=30000`, `ZERON_MOCK_CONTEXT=212000`):
  - Send, then `/compact`.
  - Shots in both themes at 1100 and at a 2-pane narrow width: the wait row, the chip, and Compacted.
  - Sample the rule hairline, the tag edge (40%), the label and meta inks, and the panel fill (`$surface.raised` against gpui `surface_card` 0.85), and name the differences.
  - Save under `shots/u20-*` and `u20-g-*`.
- **U20-M2: rule animation frame by frame.** `zeron app frames` during Checking, Compacting and settle on both apps.
  - Check: the sweep streak travels out from the label, the green fill runs from the label outward over 320 ms and fades by about 900 ms, and the icon crossfades.
  - Idle must be 0 over 10 s after the settle.
- **U20-M3: the open panel's look.** A fixture or a real classifier row with stage2 (Settings > Lab is gpui-only, so use gpui to produce one, then open the same chat on zgx). Compare the sections, the mono boxes, and the First/Second look with the accent edge.
- **U20-M4: the ring and its card.** A chat with an idle plan (`ZERON_IDLE_COMPACT_MIN_TOKENS=1` on a Claude mock, if available):
  - Shoot the dot, the accent and busy inks, the section rows, and the Prompt cache ticking (10 to 11 frames in 10 s while open, 0 closed).
  - Shoot the copy chip's warning wash.
  - Shoot the resume card's colours on a real 70-minute idle Claude chat, read only. Never press Compact on Reina's chats.
- **U20-M5: the `/context` card.** Run a real Claude Code `/context` in a Dev chat only if Reina allows a real Claude run. Otherwise compare against a gpui card fed the same note. Check the series colours and the legend at 50%.
- **U20-M6: Settings > Compaction.** Shots against gpui's Agents > Compaction in both themes, and the segmented controls.

## Files touched

- Host: `apps/zgx/src/chat.rs`, `apps/zgx/src/settings.rs`.
- UI: `ui/ds/compaction.luau` (new), `ui/ds/compaction_context.luau` (new), `ui/ds/transcript.luau`, `ui/ds/composer.luau`, `ui/ds/context_usage.luau`, `ui/ds/locale_en.luau`, `ui/screens/chat/composer.luau`, `ui/screens/chat/session.luau`, `ui/screens/chat/find.luau`, `ui/screens/settings/compaction.luau` (new), `ui/screens/settings/init.luau`, `ui/locales/en.json`, `ui/locales/zh-Hans.json`.
- Fixtures and tests: `ui/chat_fixture.luau`, `ui/settings_stub.luau`, `ui/tests/chat_compaction.test.luau`, `ui/tests/settings_compaction.test.luau`.
- `ds/composer.luau` and `ds/context_usage.luau` are outside the brief's owned list. They carry small additions only (the `compaction` prop, the ring's dot and ink, the card's `more` slot), for rows the checklist hands to U20.
- v2 copies changed: `ui/templates/zeron-v2/screens/chat/composer.luau` (the same `compaction` props and resume state). The Lead blesses it.
- Checklist: verdict cells under Compaction, Claude cards, Working row, Notices, Footer (context card), Settings > Compaction, Context row, and the summary table.
