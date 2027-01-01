---
name: unslop-motion
description: Use when adding animation, transitions, loading states, success or error feedback, or micro-interactions such as like, follow, save, upload, drag to reorder, tooltips, dropdowns or sliders.
---

# Motion and states

Motion is feedback, not decoration. Every animation answers "did that work?" or "where did that come from?".

## Core timings

- Every tap answers within 100ms: pressed state (scale about 0.97, or 1px down), then busy, then result.
- Entrances 200 to 250ms from scale 0.95 and opacity 0. Exits about 150ms. Never pop in at full size.
- Micro-interactions finish in 150 to 300ms.
- List and grid entrances stagger about 60ms per item, with a cap on the total.
- Use ease-out for entrances, ease-in for exits. No bouncy springs on business UI.
- Drags, swipes and sheets: follow the pointer 1:1, use springs (no bounce by default, a little only after a flick), stay interruptible, keep the release speed and snap to the nearest stop, rubber-band at edges. Never linear easing.
- Card hover: scale about 1.01 with cubic-bezier(0, 0, 0.5, 1) over about 300ms, identical on every card. Bigger elements get smaller hover scales. ease-in-out feels laggy on hover because it starts slow.
- State changes move instead of cutting: theme switches spread from the toggle, steppers fill toward the next step, skeletons crossfade in the same boxes, removed rows leave before the rest close the gap, and empty states rise in after the last item collapses. Specs in the reference file.
- AI builders skip high-craft transitions unless asked. When a screen has one key moment, pick one from the reference file (text morph on a status button, arc path into a cart, squash and stretch on a toggle, edge glow while AI works, genie into a saved place) and build it well. Never several on one screen.
- Use named details from the reference file (diagonal arrow, label swap, fill sweep, struck slot, label cursor and others) on the main actions only, one or two per site. Every hover detail needs a keyboard focus version, and touch screens must work without it.

## States every feature needs

- Loading: skeletons shaped like the real layout. No spinners for page loads.
- Empty: one plain sentence and the one action that fills it.
- Error: shake the field once, then show a short inline message. Never shake without a message.
- Success: for small actions, a checkmark that draws itself (SVG stroke-dashoffset to 0) plus one word. After a big action (order, booking, submission), a confirmation with the key facts and the next step as the main button.
- Also design the failure states: offline (keep cached content, say so), slow network (real progress, a lighter option), no search results (fix the typo, suggest searches), permission denied (why, link to settings, a way without it), session expired (save their work, return them to the same place). Full list in states-motion.md.
- Optimistic updates for likes, toggles and adds, with rollback and a message only on failure.

## Navigation motion

- Menus, popovers and sheets grow from the control that opened them (transform-origin at the trigger).
- Card to detail: the card image morphs into the detail hero (View Transitions API or Framer Motion layoutId). Back reverses it and keeps the list's scroll position.
- Page changes never hard-cut: use the View Transitions API (a crossfade by default, a shared element where one thing carries over), no extra library. With reduced motion, every page transition becomes a plain fade.

## Restraint

- One signature interaction per site. Don't fade every section in on scroll.
- Numbers that change roll to the new value with tabular-nums.
- Respect prefers-reduced-motion: swap movement for a short crossfade or an instant state change, and stop anything that loops.

## Reference file

- states-motion.md: all rules plus specs for 15 common micro-interactions (download, follow, bell, voice record, search expand, floating label, slider, upvote, play/pause, file drop, radio rows, tooltip, drag to reorder, password strength, dropdown).
