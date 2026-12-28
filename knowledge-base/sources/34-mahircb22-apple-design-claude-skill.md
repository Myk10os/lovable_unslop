# Source 34: "Steve Jobs would be so angry with this" (mahircb22, Oct 16 2026)
The reel promotes a free Claude skill, "Apple Design" by Emil Kowalski (shown as 216.2K installs on skills.sh, 46.5K GitHub stars, "17 principles, design and motion"). It says the skill covers typography, spacing, hierarchy and animations, and shows a mock "Design audit" with three findings: "Body text is 14px. Too small to read.", "4 different corner radii on one page.", "Linear 300ms transitions feel robotic."

I cloned the repo (emilkowalski/skills, MIT license) and read skills/apple-design/SKILL.md (297 lines). It distills Apple's WWDC design talks for the web. The parts that were new to this knowledge base, in my words:
- Respond on press, not release, and keep feedback continuous during a drag, not only at the end.
- Every animation must be interruptible: a user can grab a closing sheet and pull it back. Animate from the current on-screen value. Gesture-driven motion uses springs, not CSS transitions.
- Spring defaults: no bounce for ordinary UI; a little bounce only after a flick or throw. Concrete values for move, rotation and sheets.
- When a drag ends, keep the finger's speed and project where it was heading, then snap to the nearest stop from there.
- Soft resistance at edges (rubber-banding) instead of a hard stop. Small drag threshold (about 10px) before committing to a direction; keep the grab offset.
- Things leave the same way they came in.
- Translucent floating layers (toolbars, sheets) with content scrolling under them; never a light translucent layer on another; a dimming scrim only for blocking tasks; a soft fade where content meets a sticky header instead of a 1px border.
- Honor reduced motion, reduced transparency and higher contrast settings.
- Type: letter spacing and line height both change with size; hierarchy comes from weight, size and line height together; respect the user's text size.
- Principles: offer undo for slips and confirmation only for destructive, irreversible actions; every screen answers where am I, where can I go, how do I get out; specific nav labels beat vague ones like "Home".

My read: the most complete free design skill seen so far, strongest on motion and gestures. It overlaps with sources 08, 21, 28 and 32 and adds a lot on physics and materials.
