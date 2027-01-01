# Components
## Quick action rows
- Show 3 or 4 actions at most and put the rest behind "More". Never let actions overflow and scroll sideways. [01]
## List rows
- Two lines: name in primary text, metadata in smaller muted text ("Sent by you · May 26"). Value on the right with secondary value muted beneath. [01]
## Buttons: depth and finish
- A single generic drop shadow makes a button look cheap. Premium buttons layer four shadows that simulate light from above: (1) inset 1px white top highlight around 35% opacity, (2) inset 2px dark bottom shade around 20%, (3) tight 1px 2px contact shadow, (4) soft 8px 24px glow with negative spread, tinted in the button's own color, never gray. [02]
- Fill with a gentle top-to-bottom gradient: the top stop a few shades lighter than the base color. The gradient should be barely noticeable. [02]
- Pressed state: move the button down 1px and swap the outer shadows for a soft inner shadow, so it feels physically pushed. [02]
- Reserve this full treatment for the primary button. Secondary and tertiary buttons stay flatter so hierarchy holds. [01, 02]
## Inputs and pickers
- Match the input to the data. For a bounded number (age, quantity, weight), a ruler/tick dial with a fixed center indicator beats a generic range slider: minor tick per unit, labeled major ticks every 10. [04]
- Make the selected value the hero: large bold number, small muted unit label under it. [04]
## Product cards
- Keep cards to what helps the decision: title, short subtitle, image, price, one action. Move legal and fine print off the card. [05]
- The card's button can be a compact pill ("Buy") on the price row instead of a big standalone button. [05]
## Verification code (OTP) inputs
- Auto-submit when the last digit is entered; no "Verify" button. Support paste of the full code and SMS autofill (autocomplete="one-time-code"). [07]
- Group 6-digit codes 3 and 3 with a visible gap. [07]
- Tiles: white on an off-white surface, active tile with a dark outline and caret. [07]
- Errors: tint every tile red and show a short "Wrong code" line under them, inline. Success: replace tiles with a drawn checkmark and "Verified". [07]
- Show where the code was sent (the masked or full number) in one muted line. [07]
- Product grid items: image tile (soft neutral background, rounded), then text on the page: small label ("Bestseller") in an accent, name, muted category, muted meta, price. No outer card. [10]
## Submit and save buttons
- The button reports its own state in place: idle "Save changes", then "Saving..." with a small inline spinner, then a success state ("✓ Saved", green), then back to idle. No separate toast needed for a simple save. [11]
- Lock the button while the request runs (disabled, aria-busy) so double taps can't submit twice. Also make the server action idempotent where possible. [11]
- Keep the button width fixed across states so the layout doesn't jump. [11]
## Forms (lead and contact)
- Floating labels; mark required with *, write "(optional)" in muted text; placeholders show a real example ("Filler 2 stops twice a shift…"), not "Enter text". [15]
- Beside the form, a numbered "what happens next" list (01 Tell us about one line, 02 ..., 03 ...). [15]
## Navigation
- Two-level nav: the active parent tab takes the sub-nav's color so parent and children read as one unit. [15]
- Keep a site's top nav to about five links: the pages most visitors came for plus one action button. Move the rest (Home, Blog, Team, FAQ, Careers, legal pages) to the footer. The logo already goes home, so a Home link is not needed. [54]
- Icons in a nav or tab bar always get a short text label. An icon alone only works for a few universal symbols (search, close, menu, cart), and even those need an aria-label. [54]
- Dropdowns stay flat: one short list (about three to seven items), then a divider and a "See all" link to the full page. No menus opening inside menus. If there is more, use a full-width panel with grouped columns or a dedicated page. [47, 54]
## Promo modals
- Structure: image, big value line, one muted support line, condition chips (min order), deadline line with a small accent dot, primary CTA naming the outcome, muted "Not now". [16]
- Turn conditions and fine print into small neutral chips instead of paragraphs. [16]
## Logo lockups and brand marks (nav bars, footers)
- Symbol plus wordmark: symbol height a whole multiple of the wordmark height, wordmark vertically centered on the symbol, gap equal to one text height. Wordmarks in caps benefit from wider letter spacing. [17]
- Row actions: one primary action as a visible button (e.g. Preview or Open), a small icon for the second most common one, and everything else, including delete, in a "..." menu set apart from them. Never place delete between frequent actions. [26]
- Form submit buttons sit directly under the last field, the full width of the form on mobile. [26]
- Show unavailable options instead of hiding them: grey them out, strike them through, make them unclickable and give the reason in text ("Booked", "Sold out"). Hiding them makes people think the list is broken. [29]

## Floating layers: toolbars, sheets, modals [34]
- Floating toolbars and sheets can be translucent (background blur plus a semi-opaque fill) with content scrolling under them. Never put a light translucent layer on top of another one; text stops being readable. [34]
- Use a dimming backdrop only for a task that blocks the page (a modal). A side panel people use alongside the page gets no dimming. The modal backdrop is strong enough that the page behind clearly recedes (around 50 to 70% black on dark UI, a lighter scrim on light UI), so the dialog is the only thing in focus. [34, 47]
- Where content scrolls under a sticky header, use a soft fade at the edge instead of a hard 1px border. [34]
- Text on translucent surfaces needs higher contrast and slightly heavier weight than on solid ones. [34]
- Scrolling inside a popup, menu, sheet, drawer or chat panel must never drag the page behind it when it hits the end (scroll chaining). Put `overscroll-behavior: contain` on the layer's scroll area. That only works on an element that actually scrolls, so a modal or sheet that covers the page also locks the page scroll while open (most dialog libraries do this already) and gives it back on close at the same position. [39]
- Nested corners (concentric radius): when one rounded shape sits inside another, inner radius = outer radius minus the outer border width minus the padding between them, so both curves share a centre and the gap stays even round the corner. A 12px card with a 1px border and 4px padding gets a 7px inner radius (12 - 1 - 4). The same 12px on both makes the corner look loose. [35, 43]
- Three zones for nested corners: while the gap is small, use the formula; as the gap grows, never go below half the outer radius; once the gap is about as large as the outer radius or more, the inner element reads as separate and uses its own normal radius from the scale. In CSS: border-radius: max(calc(var(--outer) - var(--border) - var(--gap)), calc(var(--outer) / 2)) for small gaps. [43]
- Rough sizes: controls 8 to 10px, cards 12 to 16px, panels 14 to 20px. Not everything is a pill. [35]
