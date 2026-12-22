# Source 07: "Day 2 of Removing AI Slop" phone verification code (Charles Liu reel, Nov 2026)

## Before (slop)
- Lock emoji in a tinted circle above the title.
- Title Case purple heading "Verify Your Phone Number".
- Wordy body: "We've sent a 6-digit verification code to your phone. Please enter it below to continue!"
- Six purple-outlined boxes, then a purple-to-pink gradient "Verify Code ✨" button.
- Extra line with a clock icon: "Code expires in 04:59".

## After, step by step
1. Cut extra words: "Enter the code" in sentence case, one muted line "Sent to +1 (415) 555-0132". The number is shown so the user can trust it went to the right place.
2. Remove the button: the code auto-submits when the sixth digit is entered.
3. Group the digits 3 and 3 with a small gap, the way people read codes.
4. Tile contrast: white tiles on an off-white card. The active tile gets a dark outline and a cursor.
5. Animate typing: each digit rolls in with a short blur, not an instant appear.
6. Error state: all tiles turn light red with red digits, and "Wrong code" appears in small red text. No modal, no shake-only feedback.
7. Success: the tiles give way to a checkmark that draws itself, with "Verified" beneath.
8. He also added soft iridescent ring shapes in two corners of the card. Treat this as an optional brand flourish, not a rule.
