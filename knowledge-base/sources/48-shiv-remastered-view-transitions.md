# 48. shiv.remastered: six page transitions with the View Transitions API

Reel by Shiv (shiv.remastered), Dec 20, 2026. Caption: six page transitions you can build with the View Transitions API, no animation library. Two phone mockups of a dark music app: A cuts between pages, B animates.

## Frame by frame
1. "Stop hard-cutting your pages." Songs list, A and B side by side.
2. "Six transitions. No library." Now Playing screen (album art, scrubber, play controls).
3. **Crossfade, and it's one line.** A Settings page with toggles; B fades between pages instead of cutting.
4. **Shared element, same name on both pages.** The album art is outlined on both pages; B moves the same artwork from list to Now Playing because both elements carry the same transition name.
5. **Stagger, let the new page arrive.** A Library grid of album cards plus a mini player; B brings the cards in one after another (motion itself inferred from the caption).
6. **Reduce motion on? Respect the setting, just fade.** Both phones labelled "Reduce motion: ON"; a Queue sheet ("Up next") appears with a plain fade instead of a slide.
7. End card: B lit, A dimmed, "Share to someone who needs it."
- Two of the six transitions were not captured between frames (inferred to be directional slides and a sheet, from the Queue frame), so they are not filed.

## Notes
- Confirms source 03 (shared element, back reverses) and the reduced-motion fallback. New: the View Transitions API now covers this natively in browsers, so Lovable apps do not need an animation library for page transitions; a site-wide crossfade is a single CSS rule for multi-page sites.
