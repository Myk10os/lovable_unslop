# Color
- Use color only where it carries meaning (received money is green; sent stays default text color). [01]
- Shadows and glows under colored elements are tinted with that element's color, not neutral gray or black. [02]
- One accent color used sparingly for the single thing that matters (a picker's indicator), on an otherwise neutral surface. [04]
## Tokens
- Every color in the UI comes from a semantic token named by role, never a raw hex or a palette step (no "blue-500" in components). [12]
- Name tokens as color-[element]-[priority]-[state]. Elements: bg, bg-surface, bg-fill, text, border, icon. Priority: primary, secondary, tertiary. State: default, hover, active, disabled. [12]
- Layer surfaces deliberately: page (bg) < card (bg-surface) < small filled controls (bg-fill). Each layer is a distinct, subtle step. [12]
- In Lovable (shadcn/Tailwind), map these roles onto the CSS variables in index.css (--background, --card, --muted, --primary, --border, --foreground, --muted-foreground) and extend with missing roles (e.g. --fill, --icon) instead of hardcoding colors in components. [12]
- Base surfaces: off-white or near-black, not sterile pure #FFF or #000. Cream is now an AI default, so choose it only when the brand calls for it, and then spend fewer of the other pile-up moves. [15, 19]
- One accent color, reserved for the primary CTA, active states, and a few highlighted words. Everything else stays neutral. [15]
- Color only where it carries meaning the user needs (recognizing their own tools, status). On a restrained page, third-party brand icons may keep their colors while everything else stays neutral. [18]
- The primary CTA is the brightest, highest-contrast element on every screen (on dark UI that can be a white pill). Nothing else competes with it. [02, 18]
- Take the brand palette from the product's own world (pool teal for swim gear, soil and leaf tones for a garden brand) so photos and UI feel like one thing. Sample it from the hero photography. [27]
