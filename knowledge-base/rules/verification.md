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
