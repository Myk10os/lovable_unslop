---
name: unslop-audit
description: Use when asked to review, audit, critique, polish or "unslop" a screen or page, or before calling a new page finished. Checks the design against known signs of AI-generated UI and fixes them.
---

# Slop audit

Review the screen as a senior designer would, then fix what you find.

## Steps

1. **Pile-up count.** Count how many of these appear: arrows on every button, dots between words, a label above every section, cream background, one italic serif word in the headline, sparkle icons, everything in cards, numbered 01/02/03 sections where order doesn't matter, pulsing green dots, blurry glows behind the hero, Instrument Serif, colored left borders, three icon cards in a row, pills above the headline, made-up stats, two-word sentences, every section fading in on scroll, dithered images. More than 2 means fix the extras.
2. **Hard fails.** Fix any of these on sight: purple-to-pink gradients, gradient text, generic 3D blobs, icon-in-a-colored-square feature grids, emoji in headings or buttons, hardcoded hex or raw palette classes in components, several solid buttons competing on one screen, centered text in cards, the same icon on every row, colors with no meaning, color-only status.
3. **Hierarchy.** Is there exactly one obvious primary action? Are secondary actions visibly quieter?
4. **Spacing.** Are related items tight and groups clearly separated? Is anything boxed that doesn't need a box?
5. **Copy.** Could the headline sit on any other product's site? Do buttons say what happens? Is any stat invented?
6. **States.** Do buttons show pressed, busy and done? Are there loading skeletons, empty states and inline errors?
7. **Accessibility.** Contrast at least 4.5:1, real buttons and labels, visible focus, 44px targets, reduced motion respected.
8. **Report and fix.** List what you found in plain words, grouped by severity, then make the fixes. Say which pile-up items you kept on purpose.

## Reference file

- slop-signals.md: the full list of signals with examples.
