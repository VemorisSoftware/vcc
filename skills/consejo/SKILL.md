---
name: consejo
description: "ES: Consejo de cuatro voces para decisiones ambiguas, compromisos o «¿lo hacemos o no?»: arquitecto, escéptico, pragmático y crítico opinan por separado y se llega a un veredicto con desacuerdos explícitos. Úsalo cuando hay varios caminos válidos y conviene discutirlos antes de elegir. EN: Four-voice council for ambiguous decisions, tradeoffs and go/no-go calls: architect, skeptic, pragmatist and critic weigh in separately and reach a verdict with explicit disagreement. Use when several valid paths exist and they should be debated before choosing."
---

# Consejo

## Cuándo no usarlo
| En vez de consejo | Usa |
|---|---|
| Verificar si algo está correcto | `doble-revision` |
| Dividir una función en pasos | agente `planificador` |
| Diseñar la arquitectura | agente `arquitecto` |
| Preguntas de hecho o tareas obvias | Responder o hacerlo directo |

## Las cuatro voces
| Voz | Mira |
|---|---|
| Arquitecto | Que sea correcto, mantenible y sus efectos a largo plazo |
| Escéptico | Cuestiona la premisa: ¿hace falta?, ¿hay algo más simple? |
| Pragmático | Velocidad para entregar, impacto en el usuario, realidad operativa |
| Crítico | Casos límite, riesgos, cómo falla |

## Cómo funciona
1. **La pregunta real**, en una frase, y las opciones concretas.
2. **Solo el contexto necesario.**
3. **La voz del arquitecto primero**, como base.
4. **Las otras tres por separado**, sin ver las demás (con subagentes si están disponibles), para
   que no se contagien.
5. **Síntesis con cuidado de sesgos:** no gana la mayoría por defecto; gana el mejor argumento, y
   un riesgo grave del crítico pesa aunque esté solo.

## Veredicto
```
Consejo: <decisión>
Recomendación: <opción> (confianza: alta / media / baja)
A favor: …
En contra / riesgos: …
Desacuerdo que queda: …
Qué cambiaría la decisión: …
```
La decisión final es de la persona.
