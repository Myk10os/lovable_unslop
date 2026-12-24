# Source 25: "Claude is lying to your face" (uxpapa / Shiraz Tumasyan, Dec 2026)
Hook: the AI says "Done! Checkout works as expected." It never opened the page.
"Go ahead, ask it": On a phone? NO, the pay button is cut off. With an empty cart? NO, it shows "NaN €". With a keyboard? (implied NO).
"Stop asking 'Is it done?'" Instead:
1. Write it down first (specs/checkout.md): a "Done when" checklist written before it builds. Examples: "Fits a 375 px screen, no sideways scroll", "Empty cart shows a next step, never a blank page", third item "Survives [keyboard use]" (inferred).
2. Never let it grade its own homework: "Checkout built by Claude, graded by Claude, A+" stamped "NICE TRY".
3. Fresh session, fresh eyes: a new session that never saw the build reads the spec, with one job: "Find what's broken." Result: FAIL "Pay button cut off" (375 px, step 3), FAIL "Focus disappears after the third Tab". "Found before your users did."
Ends with a pitch for the creator's paid "Spec to Ship Pro" template.
