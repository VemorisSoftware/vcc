---
name: ingenieria-agentica
description: "ES: Forma de trabajar como ingeniero con agentes: definir primero cómo se va a evaluar, descomponer en tareas verificables, elegir el modelo según la dificultad y controlar el costo. Úsalo al planificar trabajo grande hecho por agentes o al montar flujos con varios modelos. EN: Working as an engineer with agents: define evaluation first, decompose into verifiable tasks, route models by difficulty and control cost. Use when planning large agent-driven work or building multi-model workflows."
---

# Ingeniería agéntica

## 1. Evaluación primero
Antes de pedirle algo a un agente, escribe cómo vas a saber que está bien: una prueba, un comando,
una lista de criterios. Sin eso, el agente no sabe cuándo parar y tú no sabes si creerle.

## 2. Descomponer
- Tareas que se puedan verificar solas, de minutos a una hora de trabajo cada una.
- Dependencias explícitas: qué tiene que estar listo antes.
- Cada tarea con su archivo o carpeta de trabajo, para que dos agentes no pisen lo mismo.

## 3. Elegir el modelo
| Tarea | Modelo |
|---|---|
| Clasificar, extraer, formatear, resumir corto | El más barato y rápido (Haiku) |
| Programar, revisar, la mayoría del trabajo | El intermedio (Sonnet) |
| Arquitectura, depuración difícil, decisiones con poca información | El más capaz (Opus) |

Sube de modelo cuando el barato falla dos veces en lo mismo, no por defecto.

## 4. Controlar el costo
- Contexto mínimo: pasa archivos y fragmentos relevantes, no el repo entero.
- Reutiliza el prefijo del prompt para aprovechar la caché (skill `costos-llm`).
- Mide tokens y costo por tarea resuelta, no por llamada.

## 5. Humano en los puntos clave
Aprobar el plan, revisar el diff final y cualquier acción irreversible. Lo demás, el agente.

## Señales de que algo va mal
Muchas idas y vueltas sin avance, tareas que se agrandan solas, o «está listo» sin evidencia: para,
achica la tarea y vuelve a definir la evaluación.
