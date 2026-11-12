---
name: zeron-onboarding-since-sheet
description: "New since 0.2.114 sheet in shell/intros.rs, onboarding_seen ids, animated loop pages; c216f127 + docs c01cb6b4 + animation 549dd200 local main 2026-10-23 not pushed"
metadata:
  node_type: memory
  type: project
  originSessionId: 8ce48ab7-f54c-41b5-be27-66a007343f73
  modified: 2026-11-05T05:21:24.779Z
---

SUPERSEDED: c405c64b0 (2026-10-31) removed the Since, Mission and Appshots sheets. A new install gets the three-step setup; upgraders get the What's New card, which unfolds every release since the last one seen. Only the visuals remain in `intros.rs`. There is no deck to update at a release.

`crates/ui/src/shell/intros.rs` (was mission_intro.rs) owned both paged sheets: `Deck::Mission` (opens on the first Plan first, auto-acknowledged when an Orchestrated task exists) and `Deck::Since` ("New since 0.2.114", 4 pages: tasks-home, mission-tabs, sidebar-mission, supervisor-conversation). `UiSettings.onboarding_seen` holds the ids; an old settings file without the key loads empty (upgraders see the sheet), a fresh install defaults to `["since-0.2.114"]`. Using a feature marks its page so it is left out; closing marks `since-0.2.114` and it never returns. One boot sheet per launch: Since sets `appshot_welcome = false` without acknowledging it.

Since pages animate on a loop from `Intro::Open.shown` (chips filter, tab group folds + hover menu, a step finishes and the next rises, a mention types then Watched pops); reduced motion shows a fixed rest frame. Reina asked for "real animation like Mission Control" after seeing the static first version.

**Why:** Reina picked mockup v2 (4-page sheet only, no Cloud page) and rules 1-5 (never re-show onboarded/used things).

**How to apply:** Proof: `ZERON_OPEN_DIALOG=new-since` forces the sheet; set `onboardingSeen` to [] in the Dev data dir's ui-settings.json to replay it. Kill the Dev pid before relaunch: osascript quit can return -128 and `open` then re-activates the OLD process. Still open: after the v0.2.118 integration, gate Since and Appshots behind upstream's first-run flow.
