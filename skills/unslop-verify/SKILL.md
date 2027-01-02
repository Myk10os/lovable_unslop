---
name: unslop-verify
description: Use before building a new feature or flow (to write its "Done when" checks), after building it, or whenever asked "is it done?", "does it work?" or to test, QA or check a page. Tests the result against written checks instead of assuming it works.
---

# Verify

Done means tested, not written. Never report a feature as done, working or fixed without checking it this way.

## Before changing anything

- If the request can be read two ways, or the page, section or content is unclear, ask or state the reading you took.
- Change only what was asked. When fixing one section, every other section stays exactly as it was. Mention other problems instead of fixing them.
- Build the least that solves it: no extra sections, features or variants in what ships.
- If the request seems to work against the goal, say so in one line before building.
- When the look of something new is still open, first make three to five different options side by side on one throwaway page, recommend one with a reason, build only the one the person picks, and delete the rest.

## Before building

0. If you are writing the prompt yourself, write a brief, not a role and adjectives: facts about the product and audience, the brand kit and concept in concrete words, must-haves, an avoid list and the "Done when" checks. Words like premium, luxury, world-class and compelling add nothing.

1. Write a short spec for the feature in `specs/<feature>.md` with a "Done when" checklist of 3 to 7 plain checks a stranger could test.
2. Always include these three:
   - Fits a 375px phone screen: no sideways scroll, the main button fully visible.
   - Empty, zero and error data each show a helpful next step. Never a blank page, NaN, undefined or a wrong $0.00.
   - Works with the keyboard alone: every control reachable with Tab, focus always visible, Enter and Escape behave as expected.
3. Add checks for this feature's own risks (long text, big numbers, double clicks, going back mid-flow, slow loading, another language).

## After building

4. Start fresh: read only the spec, not the build history. Your job is to find what's broken, not to confirm it works.
5. Look at the real result. Open the preview or take screenshots at 375px and desktop width, click through every step, and tab through the controls. Try each empty and error case.
6. Report every check as PASS or FAIL with where it fails (width, step, input).
7. Fix the fails, then test those checks again.
8. Review the result as a designer would: who is it for, what is it trying to say, does it match the design system, has the copy been read through.
9. Finish with an honest summary: what passed, what was fixed, and anything you could not test in a browser.

## Reference file

- verification.md: the full rules.
