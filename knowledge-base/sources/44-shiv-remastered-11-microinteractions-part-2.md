# 44. shiv.remastered: your website doesn't look cheap, it moves cheap (part 2)

Reel by Shiv (shiv.remastered, design and dev), Dec 11, 2026. Each demo shows the same UI twice, "Without" and "With", where only the motion differs. A small monospace note under each gives the spec. Ends with "design: identical, features: identical, a completely different feel."

## Frame by frame
1. **Theme switching.** An "Appearance" card with a moon/sun button. Without: the theme flips at once. With: the new theme spreads out from the toggle. Note: "origin = toggle center".
2. **Progress indicators.** A 3-step "New project" stepper (Details, Team, Review). Without: the next step just lights up. With: a connector line fills down to the next node. Note: "fill to next node, 220 ms".
3. **Skeleton transition.** A "Projects" grid. Without: skeleton cards swap to real cards in a flash. With: the placeholders fade into the content. Note: "same bounds, no layout shift".
4. **Input feedback.** A "New password" field with a four-segment strength bar, "Strength (estimate)" and three rules (12+ characters, a number, a symbol). With: the bar and checks react as you type (inferred from the frames; I saw the empty starting state of both).
5. **Elastic overscroll.** A "Completed" list. Without: it stops dead at "end of list". With: it gives a little resistance past the edge, then springs back. Note: "resistance, release".
6. **Swipe actions.** An inbox. Without: a swiped row disappears and the rows below jump up. With: the row follows the finger, reveals the action, snaps, and the rest close the gap smoothly. Note: "drag, reveal, snap".
7. **Hold to confirm.** A "Delete project?" dialog ("This project and its 48 tasks will be removed"). Without: one click deletes. With: "Hold to delete" fills over time with a countdown (0.6 s shown). Note: "hold 1.2 s, early release cancels".
8. **Floating toolbar.** A "Project brief" with text selected. With: a small bold/italic/link toolbar appears right above the selection. Note: "anchor = selection bounds".
9. **Particle feedback.** A task card; ticking the checkbox strikes the title through. With: a tiny celebration burst. Note: "decorative, fades in 360 ms".
10. **Multi-selection stacking.** A file grid with three files selected and a "3 files" drag label. With (inferred, partly seen): the selected files gather into one stack that moves with the cursor.
11. **Empty states.** A task list going empty: "You're all caught up" with "View completed tasks". With: the last row collapses, then the empty state rises into place. Note: "collapse 200 ms, rise 220 ms".

## Notes
- Several overlap rules we already had (skeletons from 08, rubber-banding and swipe from 34, password strength from 21, celebration checkmark from 07). New: theme reveal from the toggle, stepper connector fill, skeleton crossfade with no layout shift, hold to confirm, toolbar anchored to selection, stacking selections, collapse then rise for empty states.
- Hold to confirm adds friction on purpose. It suits rare destructive actions that cannot be undone; anything that can be undone should just happen with an Undo (source 34).
