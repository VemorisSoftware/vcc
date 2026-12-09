---
name: trabajo-en-paralelo
description: "ES: Acelerar una tarea grande repartiéndola en carriles paralelos (subagentes, git worktrees o varias terminales con tmux) con dependencias claras, archivos separados por carril, lecturas agrupadas y una puerta de unión al final. Úsalo cuando una tarea tiene partes independientes o hay un equipo de agentes trabajando a la vez. EN: Speeding up a large task by splitting it into parallel lanes (subagents, git worktrees or several tmux terminals) with clear dependencies, separate files per lane, batched reads and a merge gate at the end. Use when a task has independent parts or a team of agents works at once."
---

# Trabajo en paralelo

## 1. Grafo de dependencias
Lista las tareas y qué necesita cada una. Las que no dependen entre sí pueden ir en paralelo.

## 2. Matriz de carriles
| Carril | Tarea | Archivos que escribe | Depende de | Cómo se verifica |
|---|---|---|---|---|
| A | API de pagos | `src/pagos/**` | — | `npm test pagos` |
| B | Pantalla de pagos | `app/pagos/**` | contrato de A | `npm test ui` |

Regla de oro: **dos carriles nunca escriben el mismo archivo.** Lo compartido (tipos, contratos)
se define primero, en un carril propio.

## 3. Cómo correr los carriles
| Herramienta | Cuándo |
|---|---|
| Subagentes de Claude Code | Tareas cortas dentro de la misma sesión |
| `git worktree` por carril | Cambios de código que se unen después por PR o merge |
| tmux con varias sesiones de agentes | Trabajo largo con distintos agentes (Claude Code, Codex, Gemini) |

Cada carril recibe su paquete de contexto (skill `busqueda-iterativa`) y su comando de verificación.

## 4. Ahorrar tiempo
- Agrupa lecturas y búsquedas en una sola llamada cuando sea posible.
- Corre las verificaciones de varios carriles juntas al final de cada ronda.

## 5. Unión
Une los carriles en orden de dependencias. Después de cada unión: build y pruebas completas. Si un
carril rompe a otro, se arregla en el carril que cambió el contrato.

## Equipos de agentes
Cada trabajo tiene dueño, alcance y estado (pendiente, en curso, en revisión, unido). Nadie toma
trabajo fuera de su alcance sin avisar.
