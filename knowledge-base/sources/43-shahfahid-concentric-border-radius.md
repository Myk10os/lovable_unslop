# 43. shahfahid.dev: concentric border radius

Reel by Shah Fahid (shahfahid.dev), Dec 26, 2026, narrated in Hindi with burned-in captions, labeled as AI content. Caption: your card radius is 12 and your button radius is 12, so why does it look off? Opens by saying even Claude gets this wrong and AI keeps producing slop.

## Frame by frame
1. A dark product card (a perfume, "Oud Noir", price, size chips) with an orange full-width "Add to bag" button sitting 4px inside the card. Red circles mark the bottom corners where the button's curve does not follow the card's.
2. A wall of identical purple "Welcome! Unlock your potential / Get Started" cards labeled AI slop, with the perfume card in the middle as the contrast.
3. Zoomed corner: card radius 12 (blue arc), button radius 12 (pink arc), padding 4. The gap at the corner is about 6px instead of 4, shown as a red sliver: the corner looks loose.
4. Step 1, same center: every rounded corner is part of a circle; when the two circles have different centers the gap changes along the curve. Fix: inner radius = outer radius minus padding, 12 minus 4 equals 8. With padding 5 it would be 7. The gap then stays even all the way round. Named "concentric border radius".
5. Step 2, count the border too: with a 1px card border the centers drift 1px apart again. Outer radius minus border minus padding: 12 minus 1 minus 4 equals 7.
6. Step 3, the exception: the formula only holds for small gaps. A graph of button radius against the gap shows three zones: follow the formula while the gap is small; never go below half the outer radius (12 divided by 2 equals 6) as the gap grows past that; once the gap is roughly as big as the outer radius, the inner element is visually separate and climbs back to its own normal radius (shown reaching 12 at a gap of 24).
7. Step 4 (inferred, partly seen): sliders for padding, border and radius with the button corner updating live, then the button turning into a "Following" state, and a closing note that he will keep making these videos.

## Notes
- Our rule from source 35 had the basic formula and a 4px floor. This reel adds the border term and replaces the fixed floor with half the outer radius, plus the point where the inner element stops following.
- The half-radius floor and the "own radius when far" zone are his curve; they match how Apple and others treat nested corners in practice, but they are a guideline, not a law.
