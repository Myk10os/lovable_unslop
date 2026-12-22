# Working in this repo

This repo holds Myk's UI/UX knowledge base and the Lovable skills built from it.

## Adding a new source (a reel, post, screenshot or site)
1. Study it and write `knowledge-base/sources/NN-creator-topic.md` with what it shows, frame by frame where useful. Mark anything you could not see as inferred.
2. Add each lesson as a rule line in the right file under `knowledge-base/rules/`, tagged with the source number, e.g. `[22]`. Merge with an existing rule when it says the same thing, and add both tags.
3. If the source contradicts an existing rule, update the old rule and say so in the changelog.
4. Add the source to the numbered list in `knowledge-base/INDEX.md`.
5. If a rule is important enough to apply to every screen, add it to `INSTRUCTIONS.md` (keep it under 10,000 characters) or to the right `SKILL.md`.
6. Run `python3 scripts/build.py`, add a dated line to `CHANGELOG.md`, commit and push to main.

## Writing rules
- Write every rule in your own words. Don't copy a creator's copy or a company's site text into `skills/`; generic examples only (`scripts/build.py` swaps known quotes).
- Plain, complete sentences. No em dashes.
- Skill names stay lowercase with hyphens; a skill's name can't be changed in Lovable after import.
