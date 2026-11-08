---
name: zeron-sidechat-send-ack
description: "false \"Not delivered\" on /sidechat and split panes; fixed b6e7e652 local main 2026-10-14 not pushed"
metadata:
  node_type: memory
  type: project
  originSessionId: 69aee60d-e339-4035-9d65-1ec70fbe770f
  modified: 2026-10-14T13:19:20.517Z
---

/sidechat tabs (shell.rs add_sidechat_surface) and split panes (shell/split.rs open_split) use `Composer::for_chat` + `Transcript::for_doc` on the SHARED main AppState; their rows land in `sub_transcripts` via `watch_subagent_doc`. Before b6e7e652 only the selected chat's transcript cleared `pending_sends`, so every send there showed "Not delivered — click to retry" after the 120s UNDELIVERED_GRACE_MS even though it ran. Fix: `confirm_landed_sends` helper called from both transcript paths (`apply_sub_transcript_frame`). Hand-started side chat tabs (shell/side_chats.rs) have their own AppState and were never affected.

**Why:** any new pane that sends through the shared state into a non-selected doc must confirm on that doc's rows.
**How to apply:** if "Not delivered" shows again on a main-chat surface, it is a different path; start at `send_undelivered` in crates/ui/src/state.rs.
