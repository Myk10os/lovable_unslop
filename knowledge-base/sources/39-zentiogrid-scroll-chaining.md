# 39. zentiogrid: scroll chaining in popups

Reel by zentiogrid, Dec 31, 2026. Caption opens by asking if you have ever scrolled to the bottom of a popup and dragged the whole site behind it.

## Frame by frame
1. Two phone mockups side by side, labeled "Apple" (badge "Locked") and "Default" (badge "Leaking"). Each shows a fake "Apple Store" background page with a "Menu" popup on top listing products down to an "End of List" row.
2. Both menus are scrolled to the bottom. On the Apple side the counter reads "BG shift: 0 px (locked)". On the default side the page behind keeps moving once the menu hits its end; the counter climbs from -19 px to -195 px ("BG dragged") and the background content visibly slides.
3. Captions: scrolling a popup moves the entire website behind it, while Apple's stays dead still. Watch both screens hit the bottom.
4. "Scroll leak, momentum breaks through": a panel labeled `overscroll-behavior: auto` shows the popup hitting bottom with no barrier and the main page drifting 220 px. Caption: it drags the whole page away.
5. "Apple boundary, momentum trapped inside": the same panel with `overscroll-behavior: contain`, a "stop wall" between popup and page, scroll leak 0%, background shift 0 px. Captions: Apple traps scroll momentum inside the popup boundary, so the background never moves a single pixel.

## Notes
- The fix shown is one CSS property on the popup's scroll area: `overscroll-behavior: contain`.
- The "Apple" side is the creator's own mockup, not a recording of apple.com.
- Not covered in the reel (my addition): the property only works on an element that actually scrolls. If a modal's content is short and doesn't scroll, the page behind still scrolls, so full-screen modals and sheets also need the page scroll locked while open. Most dialog libraries (Radix, Headless UI) already do this.
