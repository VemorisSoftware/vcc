---
description: "ES: Prepara un proyecto para trabajar con Claude Code y VCC: detecta el stack y crea CLAUDE.md con comandos reales, reglas del lenguaje y la carpeta .vcc. EN: Sets a project up for Claude Code and VCC: detects the stack and creates CLAUDE.md with real commands, language rules and the .vcc folder."
---

# /iniciar-proyecto

1. Detecta lenguajes, frameworks, gestor de paquetes, pruebas, lint y CI leyendo los archivos del proyecto.
2. Prueba los comandos de build, pruebas y lint antes de escribirlos.
3. Crea o completa `CLAUDE.md` con: qué es el proyecto, comandos, estructura, convenciones y lo que nunca se debe hacer. Si ya existe, solo agrega lo que falta y muestra el diff.
4. Ofrece instalar las reglas del lenguaje con `/reglas`.
5. Crea `.vcc/` y sugiere agregarla al `.gitignore` si el proyecto no quiere versionarla.
