# 50. aiwithrone: how the Claude Code design lead works (options, pick, review the result)

Instagram carousel by Rone Carpenter (aiwithrone), Dec 11, 2026, about 2,300 comments (comment "DESIGN" for the link). Slide 1 is a talk clip with a headline claiming Anthropic's head of design shows how to use Claude at full power. Slide 2 is a text card over the same clip.

## What the post says (slide 2, in my words)
- In a 12-minute talk, Meaghan Choi, who leads design for Claude Code at Anthropic, shows her team's daily workflow.
- She has Claude build five versions of a feature side by side, picks the best one, and reviews the finished pull request instead of reading the chat.
- The talk also covers worktrees, auto mode, skills that Claude writes for itself, and pull requests that move toward merging on their own.
- Her main lesson: Claude still has no design taste. It gives you options and you make the call.

## Checked against the talk (write-up on Towards AI, video from June 4, 2026, Dive Club Live)
- She starts from a one-line task with no mockup. A /prototype skill makes five versions in one HTML file, shows a preview and iterates.
- She now also asks Claude to choose one and explain why, but what ships is still a human decision.
- Claude builds the chosen option, tests it, checks the UI in a real browser and opens a pull request with a screenshot or recording. She reviews that result, not each step.
- Claude tends to do what it is asked rather than question a weak idea, so the request itself needs checking.
- Her review questions for a UI change: who is it for, what is it trying to say, does it match the design system, and has someone read the copy.
- I did not watch the talk itself. Points above come from the post and one written summary of the talk. The post's headline overstates her title; the talk shows a workflow, not a secret.

## Lessons for this repo
1. When the look or layout of something new is still open, make a few real alternatives side by side on one throwaway page, recommend one with a reason, let the person pick, then build only that one.
2. The person judges taste. The AI supplies options and reasons.
3. Review the finished result (preview, screenshots) against questions, not the build chat.
4. Say so when the request itself works against the goal, instead of quietly building it.
