| ID | Severity | File:line | Claim |
| --- | --- | --- | --- |
| S1 | high | apps/zgx/ui/ds/composer.luau:1690 | The model picker no longer exposes Profiles, leaving saved agent profiles unavailable to chats. |
| S2 | medium | apps/zgx/ui/ds/composer_mentions.luau:379 | Clicking a non-focusable area outside the mention popover leaves it open, contrary to the retained outside-click habit. |
| S3 | medium | apps/zgx/ui/ds/composer_mentions.luau:326 | Picking a mention by mouse moves focus away from the draft, interrupting typing. |

### S1: Saved profiles cannot be applied

Open the full model picker in a new chat and try to apply a saved profile. `ModelPicker` only renders its Profiles tab when `on_profiles` is provided (`ds/model_picker.luau:662-668`); the composer invocation provides no such callback. The settlement deleted the profile tests, including the full picker's Profiles-tab application test. The U19 report describes this tab as the route for a chat without a profile, and the settlement report explicitly identifies its disappearance. Settings can edit profiles but does not apply one to a chat. Restore the picker callback and profile-card binding for each composer, including side chats, and restore the affected behavioral coverage. The settlement report calls out an ambiguity between dropping the separate profile chip and retaining the full picker tab; the latter is documented as kept in its brief.

### S2: Outside click leaves completion open

Type `/re`, then click transcript space that does not take keyboard focus. The caret-anchored popover passes outside presses through, and its close path relies on composer blur or an explicit close (`composer_mentions.luau:274-283, 370-380`). The settlement report records that this click leaves it open; the deleted test exercised outside presses. `BRIEF-COMMON.md:8` retains click-outside closing. Close on an outside press while allowing the original press to reach its target.

### S3: Mouse selection loses the draft keyboard

Type a completion, click a result, then press an arrow or continue typing. The result is a focusable button (`composer_mentions.luau:294-327`); the settlement report records that it takes focus and the draft no longer receives the keys. The adapted test removed the assertion that keys stay in the draft. Restore draft focus after selecting a result, without reopening the chosen token.

### Coverage

Read the review brief, decisions, settlement report and commit's production-code diff for all seven fixes, plus the settlement's per-test inventory and current mention and profile picker paths. This was a static review; no app, tests, or builds were run. I did not independently trace every deleted or adapted test to its current consumer, nor verify the hover card visually or the project error through a live host. The two mention symptoms are also identified in the settlement report as unresolved rulings.
