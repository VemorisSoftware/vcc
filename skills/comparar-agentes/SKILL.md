---
name: comparar-agentes
description: "ES: Compara agentes de programación o modelos (Claude Code, Codex, Gemini CLI, Aider, Igor) en tareas propias, midiendo tasa de éxito, costo, tiempo y consistencia. Úsalo para elegir herramienta o modelo, o para ver si un cambio de configuración mejoró algo. EN: Compares coding agents or models (Claude Code, Codex, Gemini CLI, Aider, Igor) on your own tasks, measuring pass rate, cost, time and consistency. Use to choose a tool or model, or to see whether a setup change helped."
---

# Comparar agentes

Las comparaciones públicas usan tareas que no son las tuyas. Esta usa las tuyas.

## Preparar
1. **De 5 a 15 tareas reales** del proyecto, variadas (arreglar un bug, agregar una función,
   refactor, pruebas).
2. **Criterio de éxito por tarea** que se compruebe con un comando (pruebas que pasan, salida
   esperada), no a ojo.
3. **Mismo punto de partida:** cada intento en un `git worktree` o copia limpia del mismo commit.
4. **Mismo pedido** palabra por palabra para todos.

## Correr
Cada agente corre cada tarea **al menos 3 veces**. Registra por intento: éxito o fallo, tiempo,
tokens y costo, y si pidió intervención humana.

## Métricas
| Métrica | Qué dice |
|---|---|
| pass@1 | Qué tan seguido acierta a la primera |
| pass@3 | Si con reintentos llega |
| pass^3 | Si acierta **siempre** (consistencia) |
| Costo y tiempo por tarea resuelta | Cuánto cuesta cada acierto |

## Reglas
- Una diferencia de una o dos tareas con pocas repeticiones es ruido: dilo.
- No compares versiones distintas de las pruebas o del repo.
- Revisa a mano al menos un éxito de cada agente: «pasó las pruebas» a veces es haber borrado la
  prueba.

## Qué entregar
Tabla por agente y por tarea, el resumen de métricas y una recomendación con sus límites.
