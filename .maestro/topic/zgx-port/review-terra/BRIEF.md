# Secondary review brief (GPT 6.1 Terra)

Repo `/Users/reinamaccredy/Code/zeron-fork`, branch `main`. The app is Zeron; `apps/zgx` is its new UI (Rust host in `apps/zgx/src`, Luau UI in `apps/zgx/ui`), replacing the gpui app in `crates/ui`. Upstream (`zeronsh/zeron`) v0.2.138 was merged at `225207d78`; then units U27a to U29 were written on top. Reina (the owner; refer to them by name or as they/them) asked for a second, independent review before release.

## Your job

Review only your slice (given in the task). Find real defects: wrong behaviour with concrete inputs, crashes, data loss, races, security or privacy problems (secrets, a page or plugin reaching what it should not, a mock chat reaching a real model), lost user text, broken keyboard or focus paths, migrations that overwrite or drop user settings, merges that dropped one side's behaviour. Each finding needs a file and line, the concrete scenario, and why it is wrong. No style nits, no "consider adding tests", no praise.

The intent of each unit is in `.maestro/topic/zgx-port/DECISIONS.md` (section "2026-11-08" on) and the unit's report `.maestro/topic/zgx-port/<unit>-report.md` (and `-review.md`, already fixed: do not repeat what it found unless the fix is wrong). Behaviour the decisions chose on purpose is not a defect.

## Rules

- Read only. Do not edit, build, format, commit, stash or switch branches; another session is building in this checkout. You may run `git show`, `git diff`, `git log`, `rg` and read files.
- Do not run the app, tests or any model.
- Write your findings to `.maestro/topic/zgx-port/review-terra/<slice>.md`: a table (id, severity high/medium/low, file:line, one-line claim), then each finding in detail (scenario, evidence, smallest fix). End with what you read and what you did not reach. If you find nothing real, say so and list what you checked.
