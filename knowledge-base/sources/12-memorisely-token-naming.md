# Source 12: "Your AI is guessing your design tokens" (Memorisely reel, Nov 2026)
Caption: "AI can't read your mind...or your token names."
Example: a banking wallet screen (S$0 balance card, Add money / Exchange / More actions, empty transactions) taken apart layer by layer, each layer labeled with its token.

## The layers
- color-bg: the page behind everything.
- color-bg-surface: the card sitting on the page.
- color-bg-fill: the tinted circles behind the action icons.
- color-border: the thin outline on those circles.
- color-text: the labels ("Add money").
- color-icon: the glyphs inside the circles.

## The naming formula
color - [UI element] - [priority] - [state]
- Element: bg, bg-surface, bg-fill, text, border, icon
- Priority: primary, secondary, tertiary
- State: default, hover, active, disabled
Examples: color-bg-surface-secondary-hover, color-bg-fill-primary-active, color-text-primary-disabled, color-border-tertiary-default, color-icon-secondary-hover.

## Why it matters for AI
When tokens are named by role, the AI can pick the right one without guessing. Names like "blue-500" or "gray-light" force it to guess, which is how random colors creep in.
