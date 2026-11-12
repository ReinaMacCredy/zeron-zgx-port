# U4 and U5 report

## U4 verdict: do not enable

Serving inspect is over the budget, so I left the code alone. A beta build still serves no inspect, and no tracked file changed (`git status --short` shows only the four untracked paths that were there before I started).

- **CPU work:** instructions over 60 s rise 8.1%, from 23.96 G to 25.91 G. Run-to-run spread is 0.4% with inspect off and 1.3% with it on, and the ranges do not touch.
- **Memory:** footprint rises 9 MB, from 237 MB to 246 MB. These ranges do not touch either.
- **Frame time:** p95 did not get worse (off 19.88 ms, listening 19.56 ms), and frame count is the same.
- **CPU seconds are weaker evidence:** 8.80 s becomes 9.76 s (+11%), but those ranges overlap, because other agents' builds were running. I read "no measurable worsening" strictly and counted instructions as the measure. By CPU seconds alone it would pass.

**This is Reina's call if she wants it anyway.** The cost is about 1.6% of one core, under a load that scrolls and streams without pause. Earlier idle runs showed no cost. A person would not see it in frame time.

## Numbers

Listening means `--inspect` with no client connected, which is the state a shipped build would be in. Connected means one client asking for `frames` once a second. Every arm ran the same 60 s window at the same size (1512x949, checked in each run). Runs were ordered ABBA.

### CPU and memory (runs without the frame log)

Median [min..max].

| Arm | Runs | Instructions (G) | Cycles (G) | CPU s | RSS MB | Footprint MB |
|---|---|---|---|---|---|---|
| off | 4 | 23.96 [23.89..23.98] | 22.42 [20.61..23.24] | 8.80 [7.99..9.33] | 279 [276..285] | 236.6 [233.6..238.0] |
| listening | 4 | 25.91 [25.82..26.15] | 23.86 [23.21..25.06] | 9.76 [8.72..10.14] | 289 [282..294] | 245.7 [241.3..248.2] |
| connected | 1 | 26.21 | 24.55 | 9.58 | 291 | 251.4 |

### Frames (runs with `ZGX_PRESENT_LOG=1`)

Gap between presents, in ms.

| Arm | Runs | Frames | p50 | p95 | p99 | Instructions (G) |
|---|---|---|---|---|---|---|
| off | 3 clean | 5588 [5569..5591] | 8.64 [8.62..8.80] | 19.88 [19.22..20.57] | 23.96 [23.52..24.83] | 30.60 [30.41..30.97] |
| listening | 4 | 5582 [5562..5629] | 8.64 [8.59..8.66] | 19.56 [18.90..20.04] | 23.92 [23.42..24.24] | 32.55 [32.02..32.88] |
| connected | 1 | 5573 | 8.78 | 20.57 | 24.00 | 33.64 |

**One run is excluded:** `a7-off+plog` drew at 30 fps for its whole window (2153 frames, p95 41.70 ms, 18.00 G instructions). Its window size and on-screen flag matched the other runs, and the cause is unknown. It is an inspect-off run, so dropping it does not help the inspect arm. Every run and its load figures are in `.maestro/topic/zgx-port/u4/analysis.txt`.

**The load matched across arms.** Every run ended with 18 rows and about 1750 scroll ticks, apart from a7 (1577 ticks).

### Commands

```sh
python3 .maestro/topic/zgx-port/u4/bench.py setup
python3 .maestro/topic/zgx-port/u4/bench.py series a off listen listen off off+plog listen+plog listen+plog off+plog off listen listen off off+plog listen+plog listen+plog off+plog connected connected+plog
python3 .maestro/topic/zgx-port/u4/analyze.py a
```

- `bench.py` runs the release, non-beta `zeron-zgx main [--inspect]` on a dead edge, with its own engine on port 49871 and `HOME` under the lab folder.
- `gen_script.py` writes the mock chat (`mock.json`): 8 seed turns, then a stream that outlasts every window. Each 24-character delta arrives about every 340 ms: the script's 40 ms sleep plus `ZERON_MOCK_DELAY_MS=300`, which also applies to scripted steps.
- `freeze_ui.py` makes a frozen copy of `apps/zgx/ui`, so the other agent's Luau saves could not change the load. It adds to that copy only: a timer that opens the chat, and a driver that alternates 15 s following the stream with 15 s scrolling 9 px every 16 ms.
- Raw results are in `results.jsonl`, and frame timestamps in `frames-*.txt.gz`, both in `.maestro/topic/zgx-port/u4/`. The run folders that hold full logs are still in `target/zgx-dev71`.

### What the measures miss

- **Frames:** `ZGX_PRESENT_LOG` is the only frame measure that works in both states. It stamps the hand-off of a frame, not its appearance on screen, and a frame with nothing to draw never shows.
- **Frame gaps are not very sensitive:** they follow the display's pace, so extra work stays hidden until a frame misses its deadline. They are also two-speed, about 120 fps while scrolling and about 64 fps while following. That is why CPU work decides the verdict.
- **The log has a cost:** it adds about 6.6 G instructions per 60 s, the same in both arms. I took the CPU figures from runs without it.
- **The stream is slow:** about 3 deltas a second is well below a fast model, so the streaming half of the load is light. A faster stream could change the cost either way; the A/B compares like with like.
- **Scrolling is scripted:** the offset is set from a timer, not wheel input, so hit testing and input dispatch do not run. Nothing here measures input latency.
- **`ZGX_RENDER_WHEN_COVERED=1` is set in every arm:** this let me avoid taking the front window from Reina, but zgx's docs say it is not for measuring what a person sees. The a7 slowdown may be related, though I have no evidence either way.
- **Build:** this is not a beta-feature build. The inspect path is the same code, but I did not run a beta. The coordinator's warning therefore did not come into play: `find ~/Library/Application\ Support/zeron-beta -newermt "2026-11-05 17:51:00"` returned 0 entries.
- **Length and load:** runs last about 90 s. The machine load ranged from 6 to 122, and instructions resist that better than time does, but not perfectly.
- **Connected:** only two runs, so treat those rows as a rough reading.
- **Cause of the cost:** I read this but did not measure the split. `Session::new` in zgx-script turns on assistive names, class exposure, layout warnings, tracing and per-phase counters, and they stay on while inspect serves.

## What "at the owner's switch" would mean

Nothing is applied. This is the choice if Reina accepts the cost.

**Choice:** the beta serves inspect whenever it runs, and the existing Lab switch stays the gate for agents only.

**Why:**
- gpui's driver starts on every launch, whatever the switch says (`crates/ui/src/lib.rs:387`).
- The switch is `ToolGroup::UiDriver` in the engine's tool settings, and only `zeron mcp` reads it (read, not run).
- Binding the socket only while the switch is on would block `zeron app` in a shell when it is off, which Reina ruled out. It would also need the app to read settings at launch and react to later changes.

**The change is more than the one line:**
- `apps/zgx/src/main.rs`: `let mut inspect = cfg!(feature = "beta");`.
- `apps/zgx/src/app_api.rs` needs changes and is outside my scope. Its label defaults to "Zeron Beta Dev", it reads `ZERON_DEV_APP_NAME` from the environment, and `bundle_path` is `None`. A shipped build should say "Zeron Beta" and read no environment.
- `main.rs:432` serves setup's window with inspect off, and closing the intro drops the descriptor, so a first launch through the intro would lose it.
- `main.rs:259` turns on layout warnings, which a beta should probably not write to its log.

**Consequences she should know:**
- A beta would answer clicks (`input: true`). A chat on another engine passes the own-port check, so a Dev chat at Ask could click the real Beta (read from the code and its test, not run). The reach she decided allows this, and gpui release is safe from it only because it reports `input: false`.
- SPEC's "`zeron app list` shows a beta build when its switch is on" would become "always", and I found no Lab section or App API row under `apps/zgx/ui/screens/settings`, so on zgx the switch could only be set from gpui for now.

## U5: proven, on a real chat and on zgx, in two parts

**Part A used a real chat, but on a gpui Dev, not zgx. Part B ran on zgx, but was not a real chat.** The check lives in the shared client (`crates/mcp/src/ui_driver.rs`), so together they cover the condition.

| Condition | Real Haiku chat on gpui Dev 74 | `zeron mcp` on zgx Dev 73 |
|---|---|---|
| Full, target named | clicked, route became `inbox` | clicked, Settings opened |
| Full, unnamed | refused | refused |
| Ask, target named | refused, after the owner approved the call | refused |
| Ask, unnamed | refused, after the owner approved the call | refused |

### Why the zgx Dev could not run a real chat

Both reasons come from a zgx Dev's engine having its own `HOME`, and they apply to a standard `zeron app launch --zgx`:

1. **No login.** The engine runs with `CLAUDE_CONFIG_DIR=target/zgx-dev<N>/home/.claude`, and `claude auth status` in that environment says `"loggedIn": false`. Under the brief I did not lift that isolation to reach Reina's login.
2. **A chat cannot see its own app.** The app writes its descriptor to the real `~/.zeron/run`, while the chat's tools look in the engine's home. With the exact environment of a chat, on a standard launch of Dev 73:

```text
>>> app_inspect {"action": "list"}
isError=False
[]

>>> app_drive {"action": "click", "node": "\"Settings\"", "target": "Zeron Beta Dev 73"}
isError=True
no running Zeron app serves the UI driver: /Users/reinamaccredy/Code/zeron-fork/target/zgx-dev73/home/.zeron/run has no live ui-<pid>.json
```

So no chat on a standard zgx Dev can use `app_drive` on itself at any level, which `docs/app-api.md` does not say. The fix site is `scripts/run-zgx-dev.sh`, outside my scope.

### Part A: real chat, gpui Dev 74, model Haiku

I used a gpui Dev because its engine uses the real `HOME`, so the Claude login is already available to the harness. It ran on the dead edge (`ZERON_EDGE_URL=http://127.0.0.1:9`, checked with `ps -E`). Onboarding was skipped by seeding `ui-settings.json`, and no Continue or Sign in button was pressed. Claude's session log reports the model as `claude-haiku-5-5`.

Chat `u5 full` (access absent from the config, which defaults to full-access), word for word from that log:

```text
CALL mcp__zeron__app_drive {"action": "click", "select": "Button \"Inbox\""}
RESULT isError= True
app_drive does not drive Zeron Dev 74 (pid 65056): it serves this chat's engine on port 49874, so its input could approve this chat's own requests. Pass a Zeron Dev bundle with its own engine as `target`; a chat at Full access may name this app as `target`.
live targets (pid label build ipcPort):
  64788 Zeron release 27654
  31276 Zeron Beta Dev 60 release 49860
  65056 Zeron Dev 74 debug 49874
CALL mcp__zeron__app_drive {"action": "click", "select": "Button \"Inbox\"", "target": "Zeron Dev 74"}
RESULT isError= None
{
  "frame": 2123
}
```

`zeron app state` read the route as `chat` before and `inbox` after.

Chat `u5 ask` (config access `supervised`). Claude asked "Claude wants to use App Drive. Allow it?" for each call, and I answered Yes through `zeron app`, so the tool itself ran. Both calls were still refused:

```text
CALL mcp__zeron__app_drive {"action": "click", "select": "Button \"Usage\"", "target": "Zeron Dev 74"}
CALL mcp__zeron__app_drive {"action": "click", "select": "Button \"Usage\""}
RESULT isError= True
app_drive does not drive Zeron Dev 74 (pid 65056): it serves this chat's engine on port 49874, so its input could approve this chat's own requests. Pass a Zeron Dev bundle with its own engine as `target`; a chat at Full access may name this app as `target`.
live targets (pid label build ipcPort):
  64788 Zeron release 27654
  31276 Zeron Beta Dev 60 release 49860
  65056 Zeron Dev 74 debug 49874
RESULT isError= True
app_drive does not drive Zeron Dev 74 (pid 65056): it serves this chat's engine on port 49874, so its input could approve this chat's own requests. Pass a Zeron Dev bundle with its own engine as `target`; a chat at Full access may name this app as `target`.
live targets (pid label build ipcPort):
  64788 Zeron release 27654
  31276 Zeron Beta Dev 60 release 49860
  65056 Zeron Dev 74 debug 49874
```

The model sent these two together, so their order in the log is not proof of which reply answers which call, but the replies are identical. The route stayed on `chat`. The full log is in `.maestro/topic/zgx-port/u4/u5/gpui-real-chat-transcript.txt`.

### Part B: zgx Dev 73, not a real chat

**This was a `zeron mcp` run, not a real chat: no model called the tool.** I got as close as I could to a chat's environment:
- Two chats ran live on the mock harness, one at Full and one at Ask.
- `ZERON_MOCK_TOOL_SERVER_FILE` gave me the exact command, arguments, run secret and token file the engine hands each chat.
- `mcp_call.py` ran that command with the engine's own `HOME`, `CLAUDE_CONFIG_DIR`, `CODEX_HOME`, `ZERON_DATA_DIR`, `ZERON_IPC_PORT` and `ZERON_EDGE_URL`.

**One departure:** I relaunched the app by hand with `HOME=target/zgx-dev73/home`, so that it publishes where the chat looks. That is the fix for the second reason above, applied to this run only.

The effect was checked with a tree read after each call:

```text
tree before:  @868 checkbox "Settings" 223,906 30x30 unchecked; @777 button "Back" 120,9 24x24 disabled;
>>> app_drive {"action": "click", "node": "@868", "target": "Zeron Beta Dev 73"}     [chat u5 ask]
isError=True
app_drive does not drive Zeron Beta Dev 73 (pid 58860): it serves this chat's engine on port 49873, so its input could approve this chat's own requests. Pass a Zeron Dev bundle with its own engine as `target`; a chat at Full access may name this app as `target`.
live targets (pid label build ipcPort):
  58860 Zeron Beta Dev 73 release 49873
tree after ask named:  @868 checkbox "Settings" 223,906 30x30 unchecked; @777 button "Back" 120,9 24x24 disabled;
>>> app_drive {"action": "click", "node": "@868"}     [chat u5 full]
isError=True
app_drive does not drive Zeron Beta Dev 73 (pid 58860): it serves this chat's engine on port 49873, so its input could approve this chat's own requests. Pass a Zeron Dev bundle with its own engine as `target`; a chat at Full access may name this app as `target`.
live targets (pid label build ipcPort):
  58860 Zeron Beta Dev 73 release 49873
tree after full unnamed:  @868 checkbox "Settings" 223,906 30x30 unchecked; @777 button "Back" 120,9 24x24 disabled;
>>> app_drive {"action": "click", "node": "@868", "target": "Zeron Beta Dev 73"}     [chat u5 full]
isError=False
clicked @868
tree after full named:  @868 checkbox "Settings" 0,0 0x0 hidden checked; @1393 button "Back to chats" 13,50 240x28;
```

The Ask chat with no target got the same refusal in the first pass; its full text is in `.maestro/topic/zgx-port/u4/u5/zgx-dev-matrix.txt`, along with the tools list and `app_inspect list` from that chat.

### Also seen in U5

- **Docs and code disagree on `target: "self"`.** `docs/app-api.md:154` says `self` is "the same as omitted", which would refuse. `crates/mcp/src/ui_driver.rs:356` admits any target that is present, so a Full chat's `self` clicks (`clicked @1537`). One of them should change.
- The refusal's list shows a Dev chat the other live apps, including the real "Zeron". The tool only compares the chat's own engine port.

## `zeron app list` missing an app: real

**The symptom is real, and I reproduced it on my own Dev. Why it happened to Dev 60, 61 and 62 is not determined.**

Evidence for Dev 61 and 62 (pids 98489 and 920), read only:
- Both processes were alive, and their sockets accepted a connection. I sent nothing on them.
- `~/.zeron/run/ui-98489.json` and `ui-920.json` were gone.
- The only code that removes them while the app runs is `list_in` (`crates/mcp/src/ui_driver.rs`), when a connect fails with `ConnectionRefused` or `NotFound`. The app writes its descriptor once, so one failure loses the entry until it relaunches. U7 logged the same mechanism.

**Repro on my own Dev 73** (`u5/list-prune-repro.txt`): macOS refuses a unix socket connect once 128 connections are waiting to be accepted. With the app stopped and that queue full, one `zeron app list` removed the entry. After the app continued, it stayed off the list while its socket still answered.

**Ruled out:**
- Older binaries do not prune a live socket. `zeron ui list` from `/Applications/Zeron.app` and from Dev 66 both kept the entry, in a private `HOME`.
- A sandboxed client gets `EPERM`, which is not pruned.

**Not explained:** what filled or stalled those queues today. My repro used a stopped process, which does not show the same thing happened to them.

**Dev 66 is missing for a different reason:** its `HOME` is `target/zgx-lab/beta-home`, so its descriptor lives in that run folder.

I did not change this, as the brief asked. The fix site would be `list_in`, deleting a descriptor only when the pid is gone.

## Left behind

- **Lab folders are still in place, about 5.3 GB:** `target/zgx-dev71`, `target/zgx-dev72`, `target/zgx-dev73`, `target/macos-dev74`. Their apps and engines have quit. AGENTS.md says to move them to `~/.Trash`, but the dcg guard blocked that `mv` (`core.filesystem:mv-sensitive-source-root-home`) and I did not work around it. They need moving by someone who can run it.
- **Files in Reina's real home from Part A:** Claude session logs at `~/.claude/projects/-Users-reinamaccredy-Code-zeron-fork-target-macos-dev74-proj-u5`. Reina's real Claude settings and hooks loaded for those two chats, and they spent two small Haiku turns of her quota.
- **Shared state:** Dev 72 and the standard launch of Dev 73 used the real `HOME`, so they share `~/Library/Application Support/zeron-zgx` with the other Devs, as every Dev does. No template was reverted.
- **Others untouched:** Beta pid 38436 and Dev 66 stayed up throughout. I did not drive Dev 60, 61, 62, 66, port 27654 or `target/package-beta`.

## Handback

```text
Status: DONE
Claim: U4 is over budget on CPU work and memory, so nothing is enabled. U5's condition holds: a real Haiku chat on a gpui Dev, and zeron mcp with a chat's environment on a zgx Dev.
Proof: bench.py series, runtime layer, 4 runs per arm plus 1 connected per log state; live refusal and click replies in u5/gpui-real-chat-transcript.txt and u5/zgx-dev-matrix.txt, runtime layer, each with its effect read back.
Assumptions not verified: a beta-feature build costs what the non-beta release build does with --inspect; "no measurable worsening" is judged on instructions, not on the noisier CPU seconds.
Residual risks: frame numbers come from a window that may have been covered; a7's 30 fps run is unexplained.
Incidental findings: a standard zgx Dev chat cannot see its own app and has no Claude login; a refused connect removes a list entry until relaunch; target "self" counts as naming the app.
```
