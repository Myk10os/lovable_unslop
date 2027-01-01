# 49. jesserurka: Apple's design guidelines turned into Claude skills

Reel by Jesse Rurka, Oct 22, 2026 (about 5,100 likes, 15,850 comments, so a comment-gated link drop). Caption, truncated on the web: Apple wrote down how it designs, 123 pages of guidelines plus the talks its designers give at WWDC, and two people turned (cut off here).

## Frame by frame
1. Animated illustration: "the greatest design company wrote down exactly" how it designs; a page stack counts up 1, 2, 3 pages while a "Claude" cursor works on a phone screen with a label "RULES USED 0".
2. "You build" a screen with Claude, and it uses none of the rules.
3. "123 pages of human interface" guidelines (the Human Interface Guidelines).
4. "Plus" talks "at Apple's yearly WWDC conference", shown as a stage with a spring curve on the screen.
5. (frames between missed) "and ask for a review": Claude marks the heading block, spacing ("24 / 24"), the bottom button, and the way things feel; chips labelled spacing, type sizes, motion. "Values illustrative."
6. "Comment" (a keyword, not captured) to get two Claude skills: one for look and apps (spacing, type sizes), one for motion and web.

## Notes
- The reel never names the repos on screen and the caption is cut off on the web, so which two skills it links is inferred. The motion and web one matches Emil Kowalski's Apple Design skill (WWDC "Designing Fluid Interfaces" translated to CSS and springs), already read for sources 34 and 36. Several public skills package the Human Interface Guidelines as an app review tool (for example raintree-technology/apple-hig-skills and dickwu/apple-design-skill); I did not confirm which one the reel means.
- The useful lesson for this repo is the workflow, not the skill: after building, ask for a review against a written standard, and check it finds concrete items (spacing, type sizes, motion). Our unslop-audit already does this.
- The Human Interface Guidelines target native Apple apps (SwiftUI, UIKit). For web apps in Lovable, use them for principles, not literal values like native control sizes.
