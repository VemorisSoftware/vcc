---
description: "EN: Guided new-feature development: understand the code, ask, design, wait for approval, implement with tests and verify. ES: igual que /nueva-funcion."
---

# /feature

1. **Request:** summarize the feature, its acceptance criteria and what is unclear.
2. **Exploration:** use the `explorador-codigo` agent on the affected area and `impacto-cambios` if it spans modules.
3. **Questions:** show the findings and ask the design and edge-case questions. Wait for the answer.
4. **Design:** use the `arquitecto` agent for the implementation plan. **Wait for approval.**
5. **Implementation:** tests first where it fits (`tdd` skill), in small commits.
6. **Verification:** `bucle-verificacion` skill until everything passes, then close with `puerta-de-cierre`.
