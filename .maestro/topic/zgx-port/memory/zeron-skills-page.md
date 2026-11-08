---
name: zeron-skills-page
description: "Skills rail page + skill dialog + composer skill pill merged local main d7017dc67 2026-11-02, not pushed; final visual proof skipped at Reina's word"
metadata:
  node_type: memory
  type: project
  originSessionId: fb2c0cb7-226c-46b4-91ed-df0b8988e14f
  modified: 2026-11-02T11:19:20.741Z
---

Skills manager (ChatGPT-style, from the stageshow mockup in .maestro/topic/skill-manager-mockup, DECISIONS.md there) merged to local main d7017dc67 on 2026-11-02, not pushed. Code in crates/ui/src/shell/skills.rs.

Gotchas found while proving it:
- `motion::menu_in_from` / `menu_out_toward` set `.relative()` + `top`, so they override an absolute layer they wrap; put the absolute div outside the animated element.
- A composer chip whose display has no CHIP_ICON_SLOT but is painted as a pill makes `chip_pad_ranges` cut inside an NBSP and panics text layout; compact skill chips now take the icon slot (sent text keeps `$name`).
- Skill copies are real duplicates across ~/.agents/skills and ~/.claude/skills, not only Stow links; grouping is by name + SKILL.md content hash.
- Dev bundle windows stop drawing (ui_driver `stale: true`, blank) when the Mac is idle/locked; `caffeinate -u` draws one frame only.

**Why:** next skills-page change should start from these facts.
**How to apply:** see [[zeron-ui-driver]] for driving Dev bundles; [[zeron-skill-chip-open]] for the older chip behavior.
