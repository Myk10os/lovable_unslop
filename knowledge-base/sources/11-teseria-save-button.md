# Source 11: Save button UX (Teseria reel, Dec 2026)
Caption: "You tapped Save, nothing happened, so you tapped again. It saved twice."
Example: a dark "Ship to" address form (Recipient, Street, City) with a save button.

## Before
Orange-to-pink gradient "🚀 Save Changes" button with a sparkle badge in the corner; no feedback on press, so the user taps twice and gets two "🎉 Address saved!" toasts.

## Six fixes
1. Use a solid fill (off-white on the dark card), no gradient.
2. Drop the emoji; sentence case, calm label: "Save changes".
3. It presses in under your finger (slight scale down on press).
4. A spinner while it works: the label becomes "Saving..." with a small spinner inside the same button.
5. (Frame missed. By the caption's logic: the button locks while saving so a second tap can't send a second request.)
6. A sound on every press (subtle click).
Result: the same button turns green with "✓ Saved" when done, then returns to normal. "Every tap gets an answer."
