# Source 31: "One file on GitHub has more than 230,000 stars, and it isn't even code" (brieftea, Nov 28 2026)
The reel covers a single CLAUDE.md file in the repo forrestchang/andrej-karpathy-skills (shown at about 236k stars and 23.4k forks). Its About text says it is one CLAUDE.md to improve Claude Code, based on Andrej Karpathy's observations about mistakes AI coding tools make. The reel quotes the problem from his post: models make wrong assumptions and run with them, don't ask for clarification, don't surface inconsistencies or tradeoffs, and don't push back.

I cloned the repo and read the file itself (65 lines). Its four rules, in my words:
1. Think before coding: state your assumptions, ask when unsure, show the options when a request can be read more than one way, and say so when a simpler way exists.
2. Simplicity first: write the least code that solves the problem. No extra features, no abstractions or settings nobody asked for.
3. Surgical changes: touch only what the request needs. Don't restyle or refactor nearby code, match the existing style, mention unrelated problems instead of fixing them.
4. Goal-driven execution: turn the task into checks you can verify (a failing test, then make it pass), and give a short plan with a check after each step.
It ends with the signs it is working: smaller diffs, fewer rewrites, and questions asked before the mistakes instead of after.

My read: written for coding, but it maps directly onto Lovable's worst habits for design work. Rule 3 is the big one: asked to change one section, Lovable often restyles the whole page. Rule 4 is already our unslop-verify skill (source 25).
