# states-motion
- Every button needs a pressed state: translate 1px down and switch to an inner shadow.
## Spatial continuity (navigation motion)
- Don't hard-cut between list and detail. The tapped card's image should morph into the detail page hero (shared element transition: View Transitions API or Framer Motion layoutId).
- Back reverses the same path: the hero shrinks back into the card it came from, and the list keeps its scroll position.
- Menus, popovers and sheets grow from the control that opened them (transform-origin at the trigger), never from screen center.
- Always provide a reduced-motion fallback (short crossfade).
- Use the browser's View Transitions API for page changes instead of adding an animation library. For a single-page app call document.startViewTransition() around the route change; for a multi-page site, @view-transition { navigation: auto; } in CSS gives a crossfade on every navigation. Never hard-cut between pages.
- Shared element: give the element the same view-transition-name on both pages (the album art in the list and on the detail page) and the browser moves it between them. Names must be unique on each page.
- A new page can stagger its main items in (cards one after another, about 40 to 60ms apart, capped), so the page arrives instead of appearing at once.
- With reduced motion on, replace every slide, scale and shared-element move with a plain short fade (in CSS, @media (prefers-reduced-motion: reduce) on the ::view-transition pseudo-elements).
## Value changes
- Animate changing numbers (vertical roll with a little motion blur) instead of swapping instantly. Roll only the digits that changed. Works on slider readouts too (an odometer).
- Give stepped controls per-step feedback: a subtle tick sound or haptic (navigator.vibrate on mobile) per step.
- Typed characters in code or number inputs can roll in with a short blur (about 150 to 200ms).
- Success moments: a checkmark that draws itself (SVG stroke-dashoffset animating to 0) plus one word.
- Error moments: shake the field once, then show the inline error (red field plus a short message). Never shake without a message.
## Motion fundamentals
- Press feedback: buttons and tappable cards scale to about 0.97 while pressed.
- Hover on cards is a lift, not a jump: scale about 1.01 (on a 400 px card that is about 2 px per edge). Scale 1.05 makes big cards leap and shove their neighbours visually.
- The bigger the element, the smaller the hover scale. Small chips and icons can take more; full-width cards take almost none.
- Use one hover move for every card in the product, same scale and timing everywhere. Consistency is what makes it feel calm.
- Hover and other user-triggered transitions use ease-out (starts fast, lands soft), for example cubic-bezier(0, 0, 0.5, 1) over about 300 ms. ease-in-out feels laggy because it starts slow right when the user acts.
- Never pop: anything that appears enters from scale(0.95) and opacity 0.
- Stagger list and grid entrances by about 60ms per item (cap the total so long lists don't drag). The same goes for a button that opens into several smaller actions: they fan out one after another from the button and fold back in reverse.
- Loading: skeletons in the shape of the real layout, not spinners.
- Exits are faster than entrances: roughly 200 to 250ms in, 150ms out. Never a 600ms close.
- Optimistic UI: update the interface immediately (like, toggle, add to list), sync in the background, roll back with a message only if it fails.
- Every tap gets an answer within about 100ms: press-in, then a loading state, then a result. Silence makes people tap again.
- An optional subtle click sound on press for key actions (off when the device is muted, never loud).
- Give a site one signature interaction (a dial nav that ticks, a stretch-and-squeeze active indicator, a page that scales back to reveal the next). One, done well, not ten.
- Headline reveal word by word or with a short glow on the key words, once, on load.
- Don't fade every section in on scroll. Save scroll motion for the one signature moment.
## Micro-interaction specs
Each gives feedback for one action and finishes in 150 to 300 ms. Always add a reduced-motion version that just changes state.
- Download / save button: idle label, then progress (ring or fill) in place, then a checkmark that draws in, then back to idle. Disable while busy.
- Follow button: swaps to "Following" in place, width animates, style drops from solid to outline (now secondary).
- Notification bell: rocks once (about ±15°, 400 ms) when a new item arrives, never on a loop.
- Voice record: the mic button gets a pulsing ring, a live waveform and an elapsed timer in tabular numbers.
- Search: icon expands into a field and focuses it; Escape or blur with empty text collapses it.
- Floating label: the placeholder moves up into a small label on focus or when filled, and stays visible.
- Slider: filled track in the accent color, value bubble above the thumb while dragging, tabular numbers.
- Upvote or like: count rolls to the new number, icon bumps (scale 1 to 1.2 to 1), update is optimistic.
- Play/Pause, menu/close and similar pairs: one icon turns into the other instead of a hard swap. If the shapes can't morph, cross-fade them with a slight scale and a small blur (a few pixels on the icon only) so it reads as one change.
- File drop: dashed zone that highlights while a file hovers over it, then shows the file name and progress. Keep a "Browse" button for keyboard users.
- Radio options as rows: the selected row gets the accent border and a filled dot; the highlight slides between rows.
- Tooltip: appears after a short delay (about 300 ms) on hover and immediately on keyboard focus; after copying, its text changes to "Copied".
- Drag to reorder: grab handle, lifted row scales slightly with a shadow, other rows slide out of the way. Offer move up / move down for keyboard users.
- Password strength: segmented bar plus a text label ("Weak", "Strong") and the rule still missing. Never color alone.
- Dropdown: menu grows from the trigger, chevron flips, hovered and keyboard-focused option tinted, selected option checked.
## Named hover and focus details
Give small interactions short names, so a brief can ask for one by name. Use one or two per site, on the main actions, not on everything.
- Diagonal arrow: on hover, the arrow in a link or button moves a few pixels up and to the right, toward where it leads.
- Label swap: on hover, the button label slides up and out while a copy slides in from below.
- Fill sweep: on hover, a fill sweeps across an outline button from one side, and the text color flips to stay readable.
- Joining dashes: a dashed outline joins into a solid line on hover, so the button looks ready.
- Quarter-turn: a plus or chevron rotates 90 degrees when its panel opens.
- Struck slot: an unavailable option (a booked time, a sold-out size) stays visible, greyed, with a line struck through it, and is not clickable. Say why in text for screen readers.
- Focus arrow: when an email field gets focus, an arrow slides into its submit button to show the next step.
- Label cursor: over a whole clickable card, the cursor becomes a small pill that names the action ("Read", "View"). Desktop only, and the card still needs a visible link for keyboard and touch users.
- Drip underline: a link underline grows in from the left on hover instead of appearing at once.
- Logo hop: one piece of the logo moves on hover. Keep it to the logo, once per hover.

## Gestures, springs and interruption
- Show feedback the moment the press starts, not when it ends. During a drag, the element follows the pointer 1:1 the whole time and keeps the offset from where it was grabbed.
- Every animation can be interrupted: if someone grabs a closing sheet, it follows the finger instead of finishing first. Start each new animation from the element's current position, never jump to the end state.
- Anything the user can drag, swipe or throw uses spring motion, not fixed-length CSS transitions. Default to springs with no bounce; add a little bounce only after a flick or throw.
- When a drag ends, keep the finger's speed and work out where it was heading, then snap to the nearest stop from that point (how good bottom sheets and carousels feel).
- At an edge, resist more the further someone pulls (rubber-banding) instead of stopping dead. Wait for about 10px of movement before deciding the drag direction.
- Things leave the way they came: a panel that slides in from the right closes to the right.
- Never use linear easing for UI transitions; it feels mechanical. Use ease-out or a spring.
- Name the properties you transition (color, background, opacity, transform), never "transition all". Never animate width, height, top, left or large blurs; they stutter.
- No looping pulse, shimmer or breathing glow on anything that is not live. At most one entrance on page load.

## Transitions AI skips unless asked
AI builders leave these out by default, so name them in the brief when you want one. Pick one or two that fit the product's signature moment, never the whole list.
- Text morph: when a button label changes (Sign in, Signing in, Signed in), letters that stay slide to their new place and only new letters fade in. Keep the button width steady.
- Arc path: when an item flies somewhere (into a cart, a folder, a collection), it travels along a gentle curve, the way thrown things move, not a straight line. Keep it under about 500ms and let the destination react (count bumps).
- Squash and stretch: a moving knob or indicator stretches slightly along its path and settles round when it lands, so it feels like it has weight. Keep the stretch small.
- Edge glow: during a long wait where the product is working for the user (an AI building a plan, a scan), a soft glow can drift around the screen edges, next to visible step-by-step progress. It is the one glow allowed to loop, because something live is happening, and it stops the moment the work is done.
- Genie: something saved or minimized shrinks and warps into the place it went, so people see where to find it. Rarely, and only where that destination matters.
- All of these need a reduced-motion version that just changes state.

## State changes that should move, not cut
Same design, same features; these are the motion details that stop a product feeling cheap. Every one needs a reduced-motion version that simply changes state.
- Theme switch: the new theme spreads out from the toggle that was pressed instead of the whole page flipping at once. Keep it under about 500ms.
- Stepper progress: when a step completes, the connector line fills toward the next step (about 220ms) before that step lights up, so progress reads as one continuous path.
- Skeleton to content: crossfade placeholders into the real content inside exactly the same boxes, so nothing shifts or jumps when data arrives.
- Removing a row (swipe, delete, archive): the row leaves first, then the rows below slide up to close the gap. Never let the list jump.
- A list going empty: the last item collapses (about 200ms), then the empty state rises into place (about 220ms), so the empty message feels like the result of the action, not a page reload.
- Hold to confirm for rare actions that cannot be undone (deleting, or sending something to other people that cannot be recalled): the button fills over about 1 to 1.5 seconds with the remaining time shown, and letting go early cancels. Keep a keyboard and screen reader path (a normal confirm step). Anything that can be undone should just happen, with Undo.
- Toolbars for selected text appear right above the selection, anchored to its bounds, and leave when the selection ends.
- Dragging several selected items: they gather into one stack under the pointer with a count, instead of one item moving and a label saying "3 files".
- A small particle burst when a task is completed is decoration: short (under about 400ms), only on meaningful completions, and never on routine clicks.

## The ten states to design before shipping
Every feature needs more than its happy path. Design each of these before calling a screen finished, and add the ones that apply to the "Done when" checks.
- Empty: say why it is empty in one plain sentence, then give one action that fills it.
- Loading: skeletons in the shape of the real layout, with anything already known (header, filters, greeting) rendered for real.
- Error: say what went wrong, whose fault it is, and what to do now. Reassure about money or data when that is the worry ("You have not been charged"). Give the fix as the primary button and another route as the secondary.
- Offline: keep the last loaded content on screen, say plainly that it is from the last visit, and show reconnecting as a small status, not a blocking screen. Disable only the actions that truly need the network.
- Slow network: after a couple of seconds, show real progress (counts or percent, never a fake bar) and offer a lighter path such as fewer images or a simpler view.
- No search results: repeat what they searched, offer the corrected spelling as a one-tap search, and show a few popular or related searches. Never a blank list.
- Permission denied: explain in one line why the permission is needed and what is not collected, link to settings, and offer a way to finish without it (upload a photo instead of using the camera).
- Session expired: save what they were doing (cart, draft, form values) before signing them out, say that it is saved, and bring them back to the same place after signing in.
- Form validation: mark each field as it becomes valid or invalid, put the message under the field in plain words, and keep it after the person leaves the field. Avoid a silently disabled submit button: keep it active and jump to the first problem on tap, or if it must be disabled, say what is missing next to it.
- Success after a big action (order, booking, submission): confirm what happened, show the key facts (number, amount, date, where), and give the next step as the primary action. Small actions keep the quick tick plus one word.
