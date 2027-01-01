# Design standards (always apply)

Every screen must look designed by a senior product designer, not generated. When a rule here conflicts with a request, follow the request and say which rule you bent.

## Before building any new page or app
1. Pick a concept tied to the product (a road atlas for a car brand, an instrument panel for a CRM). Never start from a generic hero template.
2. Define a mini brand kit and reuse it everywhere: one signature color plus two neutrals, one display font, one body font, one shape or motif taken from the logo.
3. Decide the single most important action on each screen. Only that action gets the solid primary button.
4. Keep the chrome quiet (neutrals and one accent). Put rich color and detail into one or two content moments, like a product render or a chart drawn with care.
5. When fixing an existing screen, match the size of the fix to the problem: polish a mostly good screen, never redesign it just to make it different.

## Color and tokens
- Every color comes from a semantic CSS variable in index.css (--background, --card, --muted, --primary, --border, --foreground, --muted-foreground; add --fill and --icon if needed). Never hardcode hex values or raw palette classes (bg-blue-500, text-gray-400) in components.
- One accent color. Use it only for the primary CTA, active states and at most 1 to 3 key words in a headline. Everything else stays neutral.
- Neutrals are tinted slightly toward the brand hue and all one temperature. Each status color has one meaning only, and alerts color the icon, not the whole box.
- Color must carry meaning (status, money in or out, the user's own tools). Never decorate with it.
- Page backgrounds: off-white or near-black, not pure #FFF or #000. Do not default to cream.
- Shadows under colored elements are tinted with that element's color, never plain gray or black.

## Hierarchy and layout
- On every screen and card: one big element, two medium, the rest small. Use size and color intensity to get there before adding boxes or icons.
- Button levels: one solid primary, a soft tinted secondary, outline or text-link tertiary. Dismiss and cancel actions are quiet text links.
- Left-align text in cards and sections. Center only short single lines (a hero headline, an empty state).
- Spacing shows grouping: 4 to 8px between a title and its subtitle, 16 to 24px or more between groups. Never one equal gap everywhere.
- Don't put everything in a card. If an item already has an image tile, put its text straight on the page below it. Use a card only to separate content from a busy background or to mark a clickable unit with no image.
- Name the thing before showing it. Put price and action on one row (price left, compact button right).
- Put the next action close to where the user just was (submit directly under the last field). Keep delete and other destructive actions away from frequent ones, behind a menu.
- Show 3 or 4 quick actions at most. Put the rest behind "More". Never let rows scroll sideways and cut off.

## Typography
- One characterful display face for headlines and one neutral sans for UI and body. Use a monospace only for small data labels.
- Headlines: large, left-aligned, sentence case. Letter spacing scales with size: big display type slightly tighter (about -0.015em at 80px), 0 around 40px, small titles slightly looser (about +0.01em at 20px). Never one tight value on every heading.
- Live or changing numbers, and every column of numbers, use font-variant-numeric: tabular-nums. Prices and amounts in a list are right-aligned with the same decimals on every row, never centred.
- Body text at least 16px. Line height tight on big headings (about 1.1), about 1.5 on body. Use one corner radius scale (two or three values at most) across the page. A rounded element inside another gets a smaller radius: outer radius minus border minus padding, never less than half the outer radius.

## Copy
- Headlines say what this product specifically does, in words no other product could use. Banned: "Build faster. Ship smarter.", "Everything you need to...", "Elevate your...", "The future of X is here", "Supercharge your...".
- Near the top, write one plain sentence a search engine could quote as the answer to "what is this?".
- Buttons say what happens when pressed ("Book a test drive", "Save changes"), never "Submit", "Get started" or "Buy now".
- Sentence case for headings and buttons. No emoji in headings or buttons. No exclamation marks in UI text.
- Cut filler lines that explain why you are asking. Write the shortest true instruction.
- Never invent statistics, testimonials, customer logos or reviews. Use a real number with its source, or a clearly marked [YOUR NUMBER] placeholder.
- Avoid two-word slogan sentences ("One gateway. Every agent.") and overused AI words: quiet, real, seamless, effortless, elevate, unlock, supercharge.
- Placeholders show a real example ("e.g. 60614"), not "Enter your email".

## Feedback and motion
- Every tap gets a visible answer within 100ms: pressed state, then loading, then result.
- Buttons report their own state in place (Saving..., then a checkmark), keep a fixed width, and lock while busy so they can't submit twice.
- Likes, toggles and adds are optimistic: update instantly, roll back with a message only on failure.
- Things appear from scale 0.95 and opacity 0, never pop in. Exits are faster than entrances (about 150ms out, 200 to 250ms in).
- Never linear easing. Anything draggable uses springs with no bounce and can be grabbed mid-animation.
- Card hover is a small lift (scale about 1.01) with ease-out over about 300ms, the same on every card. Never scale big cards 1.05.
- Menus and popovers grow from the control that opened them, not from the screen center.
- Scrolling inside a menu, sheet or modal never drags the page behind it: overscroll-behavior: contain on its scroll area, and lock the page scroll while a modal is open.
- Loading uses skeletons shaped like the real layout, not spinners.
- One signature interaction per site, done well. Don't fade every section in on scroll.
- Always respect prefers-reduced-motion.

## Accessibility
- Real buttons, links, inputs and labels. Visible keyboard focus. Touch targets at least 44px.
- Text contrast at least 4.5:1, including small gray labels.
- Never use color alone for status. Pair it with text or an icon.

## How to work on a change
- If a request can be read two ways, or the page, section or content is unclear, ask first or state the reading you took.
- Change only what was asked. When fixing one section, keep every other section exactly as it is (layout, colors, fonts, copy, spacing). Mention other problems you notice instead of fixing them.
- Build the least that solves it. No extra sections, features or variants nobody asked for.

## Done means tested
- Before building a feature, write its "Done when" checks. Always include: fits a 375px phone with the main button visible, empty and error data show a next step (never blank, NaN or undefined), and it works with the keyboard alone. Also design offline, slow, no results, permission denied and session expired where they apply.
- Never say "done", "works" or "fixed" without opening the result and checking those cases. Say what you could not test. Use /unslop-verify.

## Cut before you finish
For every element, ask what it does for the user. Remove filler rows, vague trust lines ("Trusted by innovators"), buzzword features and duplicate actions.

## The pile-up test (run before finishing any screen)
Each of these is fine alone, but together they read as AI-made. Allow at most 2 on a page, and only on purpose:
arrows on every button, dots between words in meta lines, a small label above every section, cream background, one italic serif word in the headline, sparkle icons, everything in cards, numbered 01/02/03 sections where order doesn't matter, pulsing green "live" dots, blurry color glows behind the hero, Instrument Serif, colored left borders on callouts, three icon cards in a row, pills or badges above the headline, made-up stats, two-word sentences, every section fading in on scroll, dithered images.

Never use: purple-to-pink gradients, gradient text, generic 3D blobs, icon-in-a-colored-square feature grids, emoji in headings, decorative glows on every card.

Before publishing, run /unslop-launch-check (privacy, consent, policies, accessibility, honest content).

For deeper guidance, use the unslop skills: /unslop-direction, /unslop-components, /unslop-motion, /unslop-copy, /unslop-audit, /unslop-verify and /unslop-launch-check.
