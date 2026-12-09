---
description: "ES: Construye una app desde una idea con el ciclo planificador, generador y evaluador: especificación, implementación y crítica dura vuelta a vuelta hasta el puntaje meta. EN: Builds an app from an idea with the planner, generator and evaluator loop: spec, implementation and tough feedback round by round until the target score."
---

# /construir-app

Argumento: la idea en una frase.

1. Agente `planificador-gan`: especificación en `spec/producto.md`. Muéstrala y **espera aprobación**.
2. Acuerda el puntaje meta (por defecto 8/10) y el máximo de vueltas (por defecto 5).
3. Alterna `generador-gan` y `evaluador-gan` hasta llegar a la meta o al límite, con un commit por vuelta.
4. Entrega: puntaje final por criterio, cómo arrancar la app y lo que falta.
