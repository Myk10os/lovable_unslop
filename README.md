# Lovable Unslop

Design rules that stop Lovable from producing generic, AI-looking UI. They are built from a growing knowledge base of UI/UX lessons, turned into one always-on instructions file and five focused Lovable skills.

## Set it up in Lovable (two steps)

**1. Paste the instructions (always on)**

Copy everything in [`INSTRUCTIONS.md`](INSTRUCTIONS.md) and paste it into Lovable under **Project settings → Instructions** (or **Workspace settings → Instructions** to cover every project). It is about 5,500 characters, under Lovable's 10,000 limit.

**2. Add the seven skills (load only when needed)**

In Lovable go to **Workspace settings → Skills → Add**, then use one of these:

- **Upload ZIP:** download each ZIP from the [`dist`](dist) folder and upload it. One ZIP per skill.
- **Import from GitHub** (only if this repo is public): paste one link per skill.
  - `https://github.com/Myk10os/lovable_unslop/tree/main/skills/unslop-direction`
  - `https://github.com/Myk10os/lovable_unslop/tree/main/skills/unslop-components`
  - `https://github.com/Myk10os/lovable_unslop/tree/main/skills/unslop-motion`
  - `https://github.com/Myk10os/lovable_unslop/tree/main/skills/unslop-copy`
  - `https://github.com/Myk10os/lovable_unslop/tree/main/skills/unslop-audit`
  - `https://github.com/Myk10os/lovable_unslop/tree/main/skills/unslop-verify`
  - `https://github.com/Myk10os/lovable_unslop/tree/main/skills/unslop-launch-check`

Only workspace owners and admins can add skills. To try it, open a project and type `/unslop-audit review this page`.

## The seven skills

| Skill | Use it for |
|---|---|
| `unslop-direction` | New pages and redesigns: concept, brand kit, color tokens, fonts, layout |
| `unslop-components` | Buttons, forms, code entry, cards, lists, modals, KPI tiles |
| `unslop-motion` | Animation, loading, success and error states, micro-interactions |
| `unslop-copy` | Headlines, button labels, form text, offers, FAQs |
| `unslop-audit` | Reviewing a finished page and fixing what looks AI-made |
| `unslop-verify` | Writing "Done when" checks before a feature, then testing the real result against them |
| `unslop-launch-check` | Before going live: privacy, consent, policy pages, accessibility, honest content (not legal advice) |

## When this repo changes

Lovable copies a skill when you add it and does not pull later changes by itself. After an update here, delete the changed skill in Lovable and add it again, and paste the new `INSTRUCTIONS.md` if it changed. [`CHANGELOG.md`](CHANGELOG.md) says what changed each time.

## What's inside

```
INSTRUCTIONS.md          paste into Lovable (always on)
skills/                  the seven Lovable skills (SKILL.md + reference files)
dist/                    the same skills as ready-to-upload ZIPs
knowledge-base/
  INDEX.md               categories and the list of sources
  rules/                 every rule, by category, tagged with its source number
  sources/               notes on each reel, post or site the rules came from
scripts/build.py         rebuilds skills/ and dist/ from knowledge-base/rules
```

The rules in `knowledge-base/rules` are the master copy. The reference files inside each skill are generated from them, so edit the rules and run `python3 scripts/build.py`. The `SKILL.md` files themselves are written by hand.
