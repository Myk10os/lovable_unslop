# 51. strategyfox: ten UI states to design before you ship

Reel by Strategy Fox, Oct 30, 2026 (about 3,300 likes). Caption: your product works when everything goes right; the real test is what it does when nothing does. The hook shows the presenter at a desk under the title "Don't ship your UI before designing these 10 states." Each state is then shown as a numbered card (01/10 to 10/10) with a one-line "Do" and a phone mockup from a home goods shopping app.

## Frame by frame (each "Do" line paraphrased)
1. Empty state: say why it is empty, then give one next step. Mockup: an empty wishlist with a heart icon, "Nothing saved yet", a line on how to save items, and one button to browse bestsellers.
2. Loading state: show the shape of what is coming, not a spinner. Mockup: header, greeting and filter chips already rendered, product cards as grey skeletons.
3. Error state: say what went wrong, whose fault it is, and how to fix it. Mockup: checkout with a soft red box, "Payment did not go through", the bank declined the card ending in four digits, and "You have not been charged." A primary button to try another card and a secondary button to pay another way.
4. No internet: keep cached content on screen and say what still works. Mockup: an amber banner "You are offline. Showing items from your last visit." over product cards, then a dark "Reconnecting..." toast.
5. Slow network: show real progress and offer a lighter path. Mockup: "Loading images 2 of 6, 33%" with a progress bar, the two loaded products visible, and a "Switch to lite mode" button.
6. No search results: fix the typo for them and suggest a next search. Mockup: "No results for" the typed words, "Did you mean" with the corrected words linked, popular searches as chips, and a full-width button to search the corrected words.
7. Permission denied: explain why you need it and give a way back. Mockup: a camera screen with a bottom sheet saying the camera is only used to scan the receipt and nothing is stored, a primary "Allow in Settings" and a secondary "Upload a photo instead".
8. Session expired: save their work before signing them out. Mockup: a dialog over the cart, "You were signed out", the reason (signed out after 30 minutes for safety), "Your cart of 3 items is saved", and "Sign in and continue".
9. Form validation (the "Do" line was not captured; inferred from the mockup): valid fields get a green check, the invalid email gets a red border and an alert icon, and Continue stays greyed out while a field is wrong. The error message under the email was animating in and is not readable in my frames.
10. Success state: confirm, reassure, then show what happens next. Mockup: a green check, "Order placed", order number and amount paid and method, arrival date, delivery address, a primary "Track order" and a secondary "Continue shopping".

## Notes
- Mostly agrees with existing rules (skeletons [08], empty states, inline errors). New: offline, slow network, no results, permission denied, session expired, and a fuller success screen after a big action.
- The success screen here is richer than our micro-interaction rule (checkmark plus one word). Both stand: small actions get the one-word tick, a completed purchase or submission gets a confirmation screen with what happens next.
- The greyed-out Continue in frame 9 is a common pattern but has a known problem: people can't tell why they can't continue. I kept our rule: keep the button active and point to the problem on tap, or if it must be disabled, say what is missing right next to it.
