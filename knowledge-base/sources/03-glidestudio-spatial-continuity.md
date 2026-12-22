# Source 03: "You tap a card. Where did the page go?" (spatial continuity)
The Glide Studio reel (Nov 2026). Example shop site, product grid to product page. Theme: "Don't cut. Carry." A site with a sense of place.

## Rules shown
1. The card becomes the page. On tap, the tapped card's image expands from its grid position into the hero of the detail page (shared element transition). Other cards fade back. No hard cut to a new page.
2. Back goes back. Back reverses the same motion: the hero shrinks into the exact card it came from, so the user lands where they left.
3. Menus start at their button. A menu grows out of the button that opened it (transform-origin at the trigger), not from the screen center or a fixed edge.

## Build notes for Lovable
- Web: View Transitions API (matching view-transition-name on the card image and the detail hero), or Framer Motion shared layout (layoutId).
- Keep scroll position on return to the grid.
- Respect prefers-reduced-motion: fall back to a quick crossfade.
