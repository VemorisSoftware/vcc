---
description: "ES: Revisa un pull request de GitHub por número o enlace: código, seguridad, pruebas, fallos silenciosos y comentarios. EN: Reviews a GitHub pull request by number or link: code, security, tests, silent failures and comments."
---

# /revisar-pr

Argumento: número o enlace del PR.

1. Obtén el diff y la descripción (`gh pr diff`, `gh pr view` o la API REST).
2. Revisa con los agentes que apliquen: `revisor` (siempre), `revisor-seguridad` si toca permisos, datos o dinero, `analista-pruebas-pr`, `cazador-fallos-silenciosos` y el revisor del lenguaje.
3. Entrega los hallazgos por severidad con archivo y línea, y un veredicto: aprobar, aprobar con cambios menores o pedir cambios.
4. **No publiques comentarios en GitHub** salvo que el usuario lo pida; entrégalos listos para copiar.
