# Source 37: "Same font. Same words. Completely different price tag." (zentiogrid, Dec 28 2026)
Frames:
- "Optical tracking: Apple vs default headline." Two cards with "MacBook Pro" in a bold grotesk. Top: letter-spacing -0.04em, labeled "tight, expensive, balanced". Bottom: letter-spacing +0.04em, labeled "default, loose, spaced out, cheap feel". Caption: "Ever wonder why Apple's giant headlines look expensive, while yours look like a cheap Word doc?"
- "Look closely at the gaps between the letters" (gaps in "Pro" highlighted).
- "Big text problem: scaling headline up." At 155px the empty space between letters grows with the font size ("+8% too wide").
- "Optical lock: -0.04em, clicked in." Tighten "until the headline clicks into place."
- "1-line CSS fix": a toggle turns letter-spacing from 0.04em to -0.04em on "iPhone 16 Pro" and a tagline; "Instantly looks like an Apple keynote."

My read: same lesson as source 32, but cruder. The "default" side is set to +0.04em, which is not the browser default (that is 0), so the before is exaggerated. One fixed -0.04em for every headline goes against sources 32 and 34, which scale tracking with size. The useful part: gaps between letters grow as type gets bigger, so the largest display sizes can take more tightening than source 32's table suggests, especially with wide grotesks like Inter.
