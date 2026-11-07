---
name: little-snitch-unsigned-cargo-helpers
description: "Little Snitch prompts \"Zeron via zeron_ui-<hash>\" for cargo test binaries; durable fix is an Any Process + No Requirement domain rule; drive LS Rules with codex-cu, not zeron computer"
metadata:
  node_type: memory
  type: reference
  originSessionId: b7d9b806-3237-4cdf-89a0-79222fe8eaef
  modified: 2026-10-17T09:28:42.967Z
---

Cargo test binaries (target/debug/deps/zeron_ui-<hash>) are ad-hoc signed, which Little Snitch 6.5 treats as "no code signature", and their hash changes per build. LS refuses to apply a Zeron "via any" rule to an unsigned via-process, so prompts keep coming and timed-out prompts pile up as Temporary deny rules.

Durable rule shape (created 2026-10-17 for models.dev): Process Any Process, Require: No Requirement, Allow, Outgoing, Domains <host>, port 443 TCP. Proven by an ad-hoc signed curl copy run under Zeron getting HTTP 200 with no prompt.

The `littlesnitch` CLI needs root. Builds before local main d980d870 (2026-10-17) time out when the zeron `computer` tool walks the LS Rules window AX tree (~1.8k rules); codex-cu `cua.getApp("Little Snitch")` reads it fine. From d980d870 the walk takes 0.48 s and sidebar rows click by ref ([[zeron-cu-native-parity]]). The installed app keeps the old behavior until it is rebuilt. Never perform the LS cell actions `_disable`, `_approve` or `_show blocklist entries`: they edit rules. The "+" Create Rule sheet's domain field needs a click then typeText; setValue does not commit.

Delete leftover Temporary deny rules after adding the allow rule: a process-specific temp deny beats the Any Process allow until Zeron quits.
