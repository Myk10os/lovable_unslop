---
name: unslop-audit
description: Use when asked to review, audit, critique, polish or "unslop" a screen or page, when given a screenshot or link and asked to improve it, or before calling a new page finished. Reviews the design through four lenses and the known signs of AI-generated UI, then fixes it.
---

# Slop audit

Review the screen as a senior designer would, then fix what you find. Work through the four lenses in order, then the slop checks.

## First, triage

Heavy slop: full redesign. Mostly designed: polish only what the audit found and keep the brand, palette, type and layout. Already good: two or three small suggestions, then stop.

## The four lenses (details in design-principles.md)

1. **Looks.** Is the hierarchy clear (one big, two medium, the rest small)? Are type, spacing and color taken from a small scale? Is the typography comfortable to read?
2. **Ease.** Is it obvious within a few seconds what this is and where to click? Is there exactly one primary action, with secondary actions visibly quieter? Do controls look clickable and give feedback?
3. **Stand out.** Is there one memorable moment, usually on the main action? Does the page have a concept of its own, or could it belong to any product?
4. **Cut.** For each element, what user outcome does it support? Remove filler rows, vague trust lines, buzzword features and duplicate actions.

## Slop checks

- **Quick flags.** A top nav with more than about five links, icons without labels in a nav or tab bar, dropdowns nested inside dropdowns, greys whose hex codes have three equal channels (#6E6E6E), body text under 16px, three or more corner radii on one page, linear easing on transitions, a light translucent layer stacked on another, more than a handful of elements in the brand colour (it belongs on buttons and links), pure grey or mixed warm and cool neutrals, solid colored alert banners, one color meaning two things (red for both delete and "new").
5. **Pile-up count.** Count how many of these appear: arrows on every button, dots between words, a label above every section, cream background, one italic serif word in the headline, sparkle icons, everything in cards, numbered 01/02/03 sections where order doesn't matter, pulsing green dots, blurry glows behind the hero, Instrument Serif, colored left borders, three icon cards in a row, pills above the headline, made-up stats, two-word sentences, every section fading in on scroll, dithered images. More than 2 means fix the extras.
6. **Hard fails.** Fix any of these on sight: purple-to-pink gradients, gradient text, generic 3D blobs, icon-in-a-colored-square feature grids, emoji in headings or buttons, hardcoded hex or raw palette classes in components, several solid buttons competing on one screen, centered text in cards, the same icon on every row, colors with no meaning, color-only status.
7. **Copy.** Could the headline sit on any other product's site? Do buttons say what happens? Is any stat invented?
8. **States.** Do buttons show pressed, busy and done? Are there loading skeletons, empty states and inline errors?
9. **Accessibility.** Contrast at least 4.5:1, real buttons and labels, visible focus, 44px targets, reduced motion respected.

## Report and fix

List what you found under each lens in plain words, most important first, then make the fixes. Say which pile-up items you kept on purpose and what you cut.

## Reference files

- design-principles.md: the four lenses in detail.
- slop-signals.md: the full list of signals with examples.
