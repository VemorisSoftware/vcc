---
name: auditoria-agentes
description: "ES: Diagnóstico completo de una aplicación con agentes o LLM en 12 capas (prompt de sistema, historial, memoria, herramientas, respuesta, persistencia) para encontrar regresiones, memoria contaminada, herramientas que no se llaman y capas ocultas que reescriben respuestas. Úsalo cuando un agente se volvió peor, inventa que usó herramientas o responde con datos viejos. EN: Full diagnosis of an agent or LLM app across 12 layers (system prompt, history, memory, tools, answer, persistence) to find regressions, polluted memory, skipped tools and hidden layers that rewrite answers. Use when an agent got worse, claims tool calls it never made or answers with stale data."
---

# Auditoría de agentes

Para Igor o cualquier app con agentes. Cuando un agente «se puso tonto», casi nunca es el modelo:
es una capa alrededor.

## Las 12 capas
| # | Capa | Qué se rompe |
|---|---|---|
| 1 | Prompt de sistema | Instrucciones que chocan o que crecieron demasiado |
| 2 | Historial de la sesión | Contexto viejo que se cuela en turnos nuevos |
| 3 | Memoria larga | Temas de otras conversaciones que contaminan esta |
| 4 | Resúmenes | Resúmenes que vuelven a entrar como si fueran hechos |
| 5 | Recuperación | La misma información repetida por varias vías |
| 6 | Elección de herramienta | El modelo se salta la herramienta obligatoria |
| 7 | Ejecución | Dice que llamó a la herramienta y no lo hizo |
| 8 | Lectura del resultado | Ignora o lee mal la salida de la herramienta |
| 9 | Forma de la respuesta | Formato roto al final |
| 10 | Interfaz | La UI, API o CLI altera una respuesta correcta |
| 11 | Reparaciones ocultas | Un segundo modelo «arregla» la respuesta sin que se vea |
| 12 | Persistencia | Estado vencido o caché usado como evidencia actual |

## Cómo auditar
1. **Alcance:** qué síntoma, desde cuándo, en qué casos.
2. **Evidencia:** prompt final real que recibe el modelo, trazas de herramientas (pedidas y
   ejecutadas), memoria cargada y respuesta antes y después de la interfaz.
3. **Mapa de fallas:** a qué capa pertenece cada síntoma, con su evidencia.
4. **Arreglos**, en este orden de preferencia:
   - Exigir herramientas **en código**, no solo en el prompt.
   - Quitar o hacer visibles las reparaciones ocultas.
   - No repetir la misma información por prompt, historial, memoria y resúmenes.
   - Memoria: las correcciones del usuario valen más que lo que afirmó el agente.
   - Pasar las respuestas sin transformarlas en la interfaz.
   - Mensajes internos como JSON tipado, no prosa libre.

## Severidad
| Nivel | Significa | Cuándo se arregla |
|---|---|---|
| Crítica | El agente actúa mal con seguridad | Antes de la próxima versión |
| Alta | Empeora seguido la exactitud | Esta semana |
| Media | Funciona pero es frágil o gasta de más | Próximo ciclo |
| Baja | Cosmético | Pendientes |

## Qué entregar
Tabla por capa (estado, evidencia, severidad), los tres arreglos principales y cómo comprobar que
funcionaron (un caso de prueba que fallaba y ahora pasa).
