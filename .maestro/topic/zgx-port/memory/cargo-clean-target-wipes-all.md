---
name: cargo-clean-target-wipes-all
description: "`cargo clean --target <triple>` without -p deletes the WHOLE target dir, not just target/<triple>; 2026-10-30 it wiped 175G of zeron-fork target"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 53952bc0-8f76-4ac3-af4e-3e273938d05b
  modified: 2026-10-30T10:03:02.236Z
---

`cargo clean --target aarch64-linux-android` (no `-p`) removed all of `target/` (debug, iOS, mobile, every macos-devN), 174.6 GiB, when only the Android triple dir was approved. Source was untouched; cost was a full rebuild.

**Why:** cargo treats `--target` as a filter only together with `-p`; alone it cleans the target dir root. `cargo clean --target-dir <dir>` on a non-cargo dir also removes 0 files.

**How to apply:** to drop one triple or subfolder, move that exact path (`mv target/<triple> ~/.Trash/` from the repo with a relative path) or use `cargo clean --target T -p <pkg>`; dry-run with `cargo clean --dry-run` first. Never run a broad clean in the shared main checkout without listing what it will remove. See [[zeron-fork-disk-hygiene]].
