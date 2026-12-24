# Source 28: "Apple's cards grow 1% on hover" (metic.studio_official, Dec 24 2026; Instagram labels it AI content)
Caption: "Apple's cards grow 1% on hover. That's it."

Frames:
- Two identical headphone product cards side by side, a cursor on each. Left grows 5% ("Yours, probably", in red), right grows 1% ("Apple").
- "On a 400 px wide card": 5% moves each edge about 10 px ("Yours jump."), 1% moves it about 2 px ("Theirs just lift.").
- "I hovered 80 cards on the Apple Store page." A tilted grid of pastel product cards, every one tagged 1%. "Same move. Every time."
- A frame I could not see, probably "Starts fast" (inferred from the next line).
- "Then lands soft." Graph over 0.3 s, shown in slow motion: the Apple curve rises quickly and flattens at the end; CSS ease-in-out starts slow. At the same moment the Apple curve is at 88%, ease-in-out at 79%.
- "Save it for your next card." CSS: transition transform .3s cubic-bezier(0,0,.5,1); hover transform scale(1.01). Figma: custom bezier 0, 0, .5, 1 at 300 ms.

My read: the values are the creator's claim about Apple's store and I did not check them on apple.com. The lesson holds either way: hover on a large card should be a small lift, the same on every card, with an ease-out that answers at once and settles gently.
