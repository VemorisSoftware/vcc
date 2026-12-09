---
description: "ES: Crea una skill nueva para VCC o para el proyecto a partir de un procedimiento que se repite, con descripción en español e inglés y su prueba. EN: Creates a new skill for VCC or the project from a repeated procedure, with a Spanish and English description and its test."
---

# /crear-skill

1. Pregunta qué procedimiento se repite, cuándo debería usarse y un ejemplo real.
2. Revisa que no exista ya una skill parecida (`ls skills/`); si existe, propón mejorarla en vez de crear otra.
3. Crea `skills/<nombre>/SKILL.md` con frontmatter `name` (igual a la carpeta) y `description` con `ES:` y `EN:` (máximo 1024 caracteres), y un cuerpo corto y accionable en español.
4. Si necesita herramientas, ponlas en `skills/<nombre>/herramientas/` y agrega una prueba en `tests/`.
5. Corre `npm test` y muestra el resultado.
