---
name: zeron-ios-keyboard-window-attach
description: "iOS attach card drawn in UIRemoteKeyboardWindow (Ruling 2), merged to integration efc2798e 2026-10-24; sim-lock chaining mistake"
metadata:
  node_type: memory
  type: project
  originSessionId: 3d8e6d73-efb2-4721-9483-d1b72bfd38d9
  modified: 2026-10-23T17:16:32.235Z
---

The iOS attach card is hosted in the keyboard's window, ChatGPT style. It was committed as b6e4f2b9 on ios-parity/attach, and the lead merged it into integration as efc2798e on 2026-10-24 and installed it on Reina's iPhone.

- `KeyboardWindow.observe()` in AppDelegate watches didBecomeVisibleNotification for a window whose type name contains "RemoteKeyboardWindow".
- The card sits in a pass-through `KeysOverlay` there. GridHost and the inputView swap remain only on the fallback path (no keyboard window, or a hardware keyboard).

Open item, on hold until Reina feels it on the phone: at about +300 to +366 ms of the morph the card is blank glass (the menu has faded out, the grid is not in yet). ChatGPT blurs straight from one into the other.

**Lesson (sim lock):** always take sim.lock.d with `mkdir L || exit 1` and gate the whole command on it. I once wrote `mkdir L && echo locked; <test>`. The mkdir failed because the merge step had just taken the lock, but the test ran anyway and overlapped the merge step's run.

**Why:** with `;` the commands after the mkdir run even when the lock is held.
**How to apply:** any lock-then-run chain in the ios-parity tools.
