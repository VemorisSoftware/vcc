---
description: "EN: Creates a new skill for VCC or the project from a repeated procedure, with a Spanish and English description and its test. ES: igual que /crear-skill."
---

# /skill-create

1. Ask which procedure repeats, when it should be used and a real example.
2. Check no similar skill exists (`ls skills/`); if one does, propose improving it instead.
3. Create `skills/<name>/SKILL.md` with frontmatter `name` (same as the folder) and a `description` with `ES:` and `EN:` (1024 characters max), and a short, actionable Spanish body.
4. If it needs tools, put them in `skills/<name>/herramientas/` and add a test under `tests/`.
5. Run `npm test` and show the result.
