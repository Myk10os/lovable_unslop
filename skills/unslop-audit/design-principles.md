# Design principles in four lenses
Run every review through four lenses, in this order: Looks, Ease, Stand out, Cut.
These summarize widely known design principles in plain words. They are not quotes from the books.

## Looks: does it look intentional?
- Hierarchy comes from size, weight and color, not from more boxes. One big, two medium, the rest small.
- Use a limited scale for type, spacing and color, and pick from it instead of inventing new values.
- Typography carries the page: comfortable line length (about 45 to 75 characters), generous line height for body text, tight for big headlines, and a clear difference between heading levels.

## Ease: is it obvious what to do?
- Each screen should be self-evident. If someone has to stop and think about where to click, fix the screen, not the user.
- People scan rather than read. Put the key words first, break text into short chunks, and make clickable things look clickable.
- Show what can be done (affordances and signifiers), map controls to what they affect, constrain choices that would cause errors, and give feedback for every action.
- Speak the user's language, keep things consistent with the platforms they already use, prevent errors before showing error messages, and let people undo.
- Follow platform conventions for navigation, touch target size and system controls (for example Apple's Human Interface Guidelines on iOS) instead of reinventing them.

## Stand out: is there something people will remember?
- Pick one or two moments to make delightful, usually the main action. Give them a clear trigger, rules, feedback and an end state (for example, the CTA turns into a checkmark when the action succeeds).
- Distinctiveness comes from the concept, the brand kit and one signature interaction, not from adding decoration.

## Cut: what doesn't earn its place?
- For every element, ask what user outcome it supports. If no one can say, remove it.
- Remove filler rows, vague trust lines ("Trusted by innovators"), buzzword features ("AI-powered synergy engine") and duplicate actions.
- Fewer, better things: one primary action, three to four options at most, one message per section. Simplicity is a decision about what to leave out.

## Ease: reaching things (Fitts's Law)
- The time to hit a target grows with distance and shrinks with size. Make frequent and primary actions big and close to where the user's eye and hand already are.
- Put the next step right after the last input: the submit button directly under the last field, the edit action next to the data it edits.
- Screen edges and corners are the easiest targets on desktop. Anything docked to an edge (a sidebar, a bottom bar, a menu button) must reach the very edge with no dead gap.
- Bigger helps, but with diminishing returns. Make targets comfortably large (at least 44px) rather than oversized.
- Keep destructive actions (delete, remove, cancel subscription) away from the actions people use most. Put them behind a menu or at the far end, styled quietly, and confirm or allow undo.

## Perception laws in practice
- Closure: a horizontal carousel lets the next card peek in from the edge (roughly a third of a card, about 40 to 60px), so people see there is more to swipe. Cards that fit exactly look like the end of the row.
- Banner blindness: never style an important notice like an ad (bright box, stripes, shouting caps at the top). Put it in the flow as a normal row with an icon, plain text and one action button, near the content it concerns.
- Shrink the task: ask for the one value that can fill the rest (postcode or ZIP first with a lookup, company name with autocomplete, address autocomplete), and let people edit what was filled. Count keystrokes; fewer wins.
- Connectedness: steps of a flow are joined by a line so they read as one group with an order. Loose circles read as separate things.
- Choice overload: show a short, curated set first (about 4 to 7), with search, filters or "show all" for the rest. Treat the number as a starting point to test.

## Forgiveness and wayfinding
- Offer undo for everyday slips. Ask for confirmation only before destructive actions that can't be undone; confirming everything trains people to click through.
- Every screen answers: where am I, where can I go, what's here, and how do I get out. Never trap the user.
- Name navigation items for what they contain ("Contracts", "Reports"), not vague umbrellas ("Home", "Hub").
- Feedback comes in four kinds: status, completion, warning and error. Validate inline as people type, not only on submit.
- Live validation details: wait until the person pauses or leaves the field before showing an error (never flag a half-typed email); show a small checking state in the field when the check needs the server; confirm a valid value with a quiet check. If the next button stays inactive until the input is valid, say what is still missing next to it, so nobody stares at a dead button.

## Quiet chrome, rich moments
- Slop spreads color and effects over the chrome: backgrounds, buttons, borders, labels. Keep the chrome quiet (tinted neutrals and one accent) and put the richness into one or two content moments, like a product render, a chart drawn with care or an image from the product's world.
- Triage before changing anything. Heavy slop gets the full redesign. A mostly designed screen gets polish only, keeping its brand, palette, type and layout. A good screen gets two or three small suggestions at most. Never change a good screen just to make it different.
