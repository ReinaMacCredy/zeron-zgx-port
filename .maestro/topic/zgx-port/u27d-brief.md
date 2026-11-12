# Brief: U27d, tok/s on the Working row and in the context ring's card; stats chip removed

Rules: `.maestro/topic/zgx-port/BRIEF-COMMON.md`, then `.maestro/topic/zgx-port/CLOUD-RULES.md` (cloud wins). Refer to Reina by name or as they/them. Base is HEAD at start on `zgx-port-cloud-138`. Tests never run a real model: mock only.
Spec: `DECISIONS.md` "2026-11-08" (tok/s: A + B; the session stats chip goes, folded into the context ring's card) and after-merge item 4; mockup `mock/after-merge.html` section 4: A, while a turn runs the Working row reads "Working 12s · 48 tok/s · 1.1k tokens" (live, as gpui); B, the context ring's hover card (upstream's `context_usage.Card`: "Context 42%", bar, "84k / 200k tokens") gains a "Last turn" part: "52 tok/s", "Output 1.2k tokens", "Cache 3:12 left" (the cache countdown). The footer's stats chip ("⏱ 52 tok/s · 3:12") is removed.
Memory: `memory/zeron-live-tps.md`, `zeron-session-stats-chip.md`, `zeron-session-cost.md`, `zeron-worked-for.md`. gpui: `crates/ui` (grep `tok/s`, `tokens_per_sec`, `session_stats`). zgx today: `ui/ds/session_stats.luau`, the host's `chat.stats`, `ui/ds/context_usage.luau` (`Card` and `Body`), the Working row (`chat_working_row.test.luau`).
Rows: `SURFACE-CHECKLIST.md` `### Context row`, the Working row rows, the session stats chip rows. Update verdict cells.

## Behavior to deliver

- A: live tok/s and output tokens on the Working row while a turn streams, from the same source and the same smoothing gpui uses (read gpui's numbers: window, update rate, when it first shows, how it rounds). It repaints at most as often as gpui's, never when nothing changes (idle 0 frames once the turn ends; no timer left).
- B: the ring's card shows the last finished turn's average tok/s, its output tokens and the cache time left (counting down once a second only while the card is open). With no finished turn yet, that part is absent.
- The stats chip is removed from the footer and from wherever else it stood; `ds/session_stats.luau` stays only if something still uses it (else delete it with its fixture and tests, saying so). The host's `chat.stats` feeds B.
- Side chats and splits get the same. v2 copies where they apply.

## Keep

Upstream's ring and card frame (percent, bar, numbers). Tokens, not dollars (no cost shown). Idle 0 frames.

## Owned scope

`ui/ds/context_usage.luau`, `ui/ds/session_stats.luau`, the Working row's file(s), `ui/ds/composer.luau` (removing the chip only), `src/chat*.rs` (`chat.stats`, live rate) as needed, fixtures, tests, locales, v2 copies. Excluded: `crates/**`, `.maestro/bundle/**`.

## Proof

Luau tests: Working row shows tok/s and tokens during a fixture stream, gone when idle; card shows Last turn after a finished turn and not before; countdown steps only while open; no stats chip in the footer. Rust test for the rate computation if it lives in the host. Falsify two. Mock Dev: a mock turn shows the live rate (the mock streams; say what rate it reads), idle frames after. Shots to the Mac list.

Report: `.maestro/topic/zgx-port/u27d-report.md`, `## Mac proof list` U27d-M1... Working tree only, nothing committed.
