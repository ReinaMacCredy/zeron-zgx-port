---
name: zeron-update-all-auto-resume
description: "T3-style Update all dialog + continue threads, and auto-resume at usage-limit reset; merged local main 9c3fbc05 2026-10-13, not pushed"
metadata:
  node_type: memory
  type: project
  originSessionId: 3dfc6167-cff0-447b-9424-1d7bda8dab72
  modified: 2026-10-13T14:31:02.059Z
---

Feature from Reina's T3 screenshot request (2026-10-13): island "Update all" opens a dialog
(per-device agent lines, "N running threads will be interrupted", "Continue threads after restarts"
box, default on, not remembered), and a usage-limited turn resumes 15s after its reset
(engine `resume_schedule.rs`, `<data_dir>/resume-schedule.json`, Settings > Providers toggle,
composer corner pill with Cancel / Resume at reset). Merged local main 9c3fbc05, not pushed.

Gotchas:
- Mock chats never count as running in the dialog (mock is not an updatable agent); a running-count
  screenshot needs a temporary build that counts HarnessId::Mock.
- PrepareRestart must flush docs (`DocHost::flush_all`) before returning: a hard kill right after
  otherwise leaves the interrupted assistant entry `streaming` on disk.
- Never click Update in a Dev bundle's dialog: real agent updates (grok/hermes/pi/opencode) would
  update the global CLIs.
- Proof knobs: `ZERON_MOCK_LIMIT_SECS=N` (mock turn ends on a limit resetting in N s),
  `ZERON_OPEN_DIALOG=update-all`; lab scripts in `.maestro/topic/update-all-auto-resume/`.

**Why:** next session touching harness updates or resume must not redo the restart-flush bug or
mistake the mock count for a defect.
**How to apply:** see [[zeron-fork-fmt-and-test-gotchas]] for formatting; dialog changes need a Dev
capture, not a pixel test.
