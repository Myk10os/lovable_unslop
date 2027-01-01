# Color
- Use color only where it carries meaning (received money is green; sent stays default text color).
- Shadows and glows under colored elements are tinted with that element's color, not neutral gray or black.
- One accent color used sparingly for the single thing that matters (a picker's indicator), on an otherwise neutral surface.
## Tokens
- Every color in the UI comes from a semantic token named by role, never a raw hex or a palette step (no "blue-500" in components).
- Name tokens as color-[element]-[priority]-[state]. Elements: bg, bg-surface, bg-fill, text, border, icon. Priority: primary, secondary, tertiary. State: default, hover, active, disabled.
- Layer surfaces deliberately: page (bg) < card (bg-surface) < small filled controls (bg-fill). Each layer is a distinct, subtle step.
- In Lovable (shadcn/Tailwind), map these roles onto the CSS variables in index.css (--background, --card, --muted, --primary, --border, --foreground, --muted-foreground) and extend with missing roles (e.g. --fill, --icon) instead of hardcoding colors in components.
- Base surfaces: off-white or near-black, not sterile pure #FFF or #000. Cream is now an AI default, so choose it only when the brand calls for it, and then spend fewer of the other pile-up moves.
- One accent color, reserved for the primary CTA, active states, and a few highlighted words. Everything else stays neutral.
- The brand colour test: count the things on a screen that use the brand colour. Logo, headline, icon circles, tinted cards and a coloured panel all count. If it is more than a handful, turn the headings dark, the icons and boxes grey or white, and leave the colour on buttons and links only. People read a screen in a black, white and grey order first, so the first colour they meet is the action.
- A brand with several logo colours still picks one of them for actions. The others go into the logo and, at most, one illustration or content moment, never onto cards, icons or section backgrounds.
- Color only where it carries meaning the user needs (recognizing their own tools, status). On a restrained page, third-party brand icons may keep their colors while everything else stays neutral.
- The primary CTA is the brightest, highest-contrast element on every screen (on dark UI that can be a white pill). Nothing else competes with it.
- Take the brand palette from the product's own world (pool teal for swim gear, soil and leaf tones for a garden brand) so photos and UI feel like one thing. Sample it from the hero photography.
- In apps and dashboards, backgrounds, surfaces, borders and text stay neutral; people look at them for hours. The color lives in the accent, the charts and the content moments. Landing pages can tint surfaces more.
- On dark themes, show depth with surface steps and hairline borders, not shadows.
## Neutrals, saturation and meaning
- Tint the neutrals: build the greys with a small amount of the brand hue (a blue product gets slightly blue greys) instead of pure grey, so surfaces and text feel part of the same palette.
- Quick check for a grey: look at the last two digits of its hex code. If red, green and blue are all equal (#6E6E6E, #888888, #333333), it is a dead grey. For a cool palette, nudge the blue channel two to six steps above red and green (#6E6E73, #86868B, #1D1D1F, #F5F5F7). For a warm palette, nudge red instead. At normal saturation the two look alike; the tint only shows when you compare them side by side, which is the point.
- One temperature: all neutrals on a screen are either warm or cool. A warm beige card on a cool grey page looks dirty.
- Saturation is a budget. Full-strength color goes to the one or two things that matter on a screen (the primary action, a critical alert icon). Secondary buttons, tags and badges use pale tints or neutrals. Nine saturated buttons means none of them stands out.
- Color the detail, not the box: an error or warning gets a colored icon or a thin colored mark on a neutral card, not a solid red or yellow banner. Destructive buttons in lists are pale red with red text; save the solid red button for the confirm step.
- Repeat the accent across its allowed spots (primary button, active nav item, selected tab, the tracked line in a chart). Seen once it looks random; seen in the same role everywhere it reads as a system. Repetition does not mean more spots.
- Same meaning, same color, everywhere: if red means danger, it never also means "new", "hot" or "sale". Pick one color per meaning (danger, success, warning, info, new) and never reuse it for decoration.
