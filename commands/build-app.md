---
description: "EN: Builds an app from an idea with the planner, generator and evaluator loop: spec, implementation and tough feedback round by round until the target score. ES: igual que /construir-app."
---

# /build-app

Argument: the idea in one sentence.

1. `planificador-gan` agent: spec in `spec/producto.md`. Show it and **wait for approval**.
2. Agree on the target score (8/10 by default) and the maximum rounds (5 by default).
3. Alternate `generador-gan` and `evaluador-gan` until the target or the limit, with one commit per round.
4. Deliver: final score per criterion, how to start the app and what is missing.
