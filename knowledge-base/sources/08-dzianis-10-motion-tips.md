# Source 08: 10 UI motion tips (Dzianis Kravchu reel, Dec 2026)
Before/after demos side by side. Values marked (shown) were on screen; values marked (default) are standard values I filled in where the frame was missed.

1. Press shrink: buttons scale down slightly while pressed. scale(0.97) (default).
2. Never pop: menus and popovers start at scale(0.95) + opacity 0 and grow in with a fade (shown). Nothing appears from nothing.
3. Trigger origin: transform-origin is the trigger, so a menu grows out of its button (shown). Same rule as source 03.
4. Stagger lists: list items arrive one after another, +60ms per item (shown).
5. Skeletons: show the layout's shape while loading instead of a spinner (demo frame missed).
6. Roll numbers: when a count changes (likes 128 to 129), roll only the digits that changed (shown).
7. Shake on error: shake the field once, then show the error message (shown). The shake says "wrong" faster than reading.
8. Draw the check: success checkmarks draw themselves with stroke-dashoffset animating to 0 (shown).
9. Exit faster: closing should be quicker than opening. Before example closed in 600ms (shown); exits around 150 to 200ms (default).
10. Be optimistic: update the UI first and sync with the server after (shown). A like turns on instantly; no spinner.
