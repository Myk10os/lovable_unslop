# Verify before calling it done
An AI builder will say "done" without checking. Done means the result was looked at and tested against written checks. [25]

## Write "Done when" first [25]
- Before building a feature, write 3 to 7 "Done when" checks in plain words, each one testable by a person with no context. Save them with the project (for example specs/<feature>.md).
- Every spec includes the three checks AI builds fail most often: fits a 375px phone screen with no sideways scroll and the main button visible; empty, zero and error data each show a helpful next step, never a blank page, NaN, undefined or $0.00 by mistake; fully usable with the keyboard alone, with visible focus that never disappears. [25]
- Add checks for the feature's own risks: long names and big numbers, slow network, double clicks, going back mid-flow, a second language, and the states from unslop-motion. [21, 25]

## Test like a stranger [25]
- Don't let the builder grade its own work. Review from a clean start: read only the spec, not the build conversation, and take the job "find what's broken."
- Actually look at the result: open the preview or take screenshots at phone and desktop widths, click through the flow, tab through it. If something can't be checked in a browser, say so instead of assuming it works.
- Report each check as PASS or FAIL with where it fails (screen width, step, input), then fix the fails and test again.
- Never write "done", "works as expected" or "fixed" for anything that wasn't checked. Say what was tested and what wasn't. [25]

## How to work on a change [31]
Adapted for design work from a widely used CLAUDE.md that sets four working rules for AI coding tools.
- Ask before assuming. If a request can be read two ways, show both and ask, or state which reading you took. If something is unclear (which page, which section, what content), ask before building. [31]
- Do the least that solves it. No extra sections, features, settings or variants nobody asked for. If a simpler design does the job, say so. This is about what ships: a throwaway options page the person asked for (see below) is allowed, and only the picked option gets built. [31, 50]
- If the request itself seems to work against the goal (it hides the main action, adds a step, repeats a message), say so in one line before building it. AI tools tend to build what they are told without questioning it. [50]
- Change only what was asked. Asked to fix one section, leave the rest of the page exactly as it is: same layout, colors, fonts, copy and spacing. Don't "tidy up" neighbouring sections. If you notice another problem, mention it and wait. [31]
- Every changed line should trace back to the request. Remove only what your own change made unused. [31]
- Turn the request into checks before building ("Done when"), give a short plan with a check after each step, and test against the checks before saying done. [25, 31]


## Options first, then pick [50]
- When the look or layout of something new is still open (a new feature, a hero, an empty state, a pricing block), build three to five real alternatives side by side on one throwaway page or route. Each one should try a different idea (layout, concept, interaction), not the same layout in another color.
- Label them plainly (A, B, C), recommend one with a one-line reason, and let the person choose. The AI supplies options and reasons; the person makes the taste call.
- Build only the chosen option into the real page, then delete the options page so the variants never ship.
- Skip this for small or clear changes. It is worth the extra work only when the direction is genuinely open.
- Review the finished result, not the build chat: look at the preview or screenshots and ask who it is for, what it is trying to say, whether it matches the design system, and whether the copy has been read through. [50]

## Writing the brief for an AI builder [52, 56]
A prompt made of a role and adjectives ("Act as a world-class designer, make it premium, compelling and modern") gives the generic AI look, because it names no facts and every adjective points at the average. Write a brief instead:
- Facts first: what the product does, who it is for, what they should do on this page, and one or two real proof points (numbers, customers, a quote you actually have).
- The direction in concrete words: the brand kit (color, fonts, motif), the one concept, and named patterns ("ticket coverflow pricing", "a comparison table inside an app window") instead of "premium" or "luxury". [52]
- Must-haves and an avoid list (for example: no gradient blobs, no three identical feature cards, no "Trusted by innovators").
- "Done when" checks a stranger could test (fits a 375px phone, empty and error states, works with the keyboard). [25]
- Keep it a brief, not a pixel spec. Exact sizes and rough sketches get copied literally. [50]
