---
description: "EN: Sets a project up for Claude Code and VCC: detects the stack and creates CLAUDE.md with real commands, language rules and the .vcc folder. ES: igual que /iniciar-proyecto."
---

# /project-init

1. Detect languages, frameworks, package manager, tests, lint and CI by reading the project files.
2. Run the build, test and lint commands before writing them down.
3. Create or complete `CLAUDE.md` with: what the project is, commands, structure, conventions and what must never be done. If it exists, only add what is missing and show the diff.
4. Offer to install the language rules with `/rules`.
5. Create `.vcc/` and suggest adding it to `.gitignore` if the project does not want to version it.
