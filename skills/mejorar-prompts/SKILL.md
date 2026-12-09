---
name: mejorar-prompts
description: "ES: Analiza un prompt en borrador (para Claude, Igor, otro chat o un agente), detecta la intención, el contexto que falta y las ambigüedades, y entrega una versión mejorada lista para pegar, con los comandos, skills o agentes de VCC que convienen. Úsalo antes de mandar un pedido largo o importante a otro chat o agente. EN: Analyzes a draft prompt (for Claude, Igor, another chat or an agent), detects intent, missing context and ambiguity, and returns an improved paste-ready version with the VCC commands, skills or agents that fit. Use before sending a long or important request to another chat or agent."
---

# Mejorar prompts

## Diagnóstico
1. **Intención:** ¿qué quiere lograr la persona, en una frase?
2. **Contexto que falta:** proyecto, versión, archivos, restricciones, ejemplos.
3. **Criterio de éxito:** ¿cómo se sabe que quedó bien? Si no está, agrégalo.
4. **Ambigüedades:** palabras que se pueden leer de dos formas, pedidos que chocan entre sí.
5. **Riesgos:** acciones destructivas o irreversibles sin confirmación pedida.
6. **Orden:** si hay varias tareas, ¿en qué orden y con qué prioridad?

## El prompt mejorado
- Contexto primero, pedido después, criterio de éxito al final.
- Una tarea principal clara; las secundarias numeradas.
- Restricciones explícitas («no toques X», «pregunta antes de Y»).
- Formato de la entrega (salida real de terminal, archivo, tabla).
- Si conviene, los comandos, skills o agentes de VCC que el otro agente debería usar.

## Reglas
- Conserva la intención y el tono de la persona; no agregues pedidos que no hizo.
- Si algo crítico falta y no se puede deducir, pregúntalo antes de entregar.
- Muestra qué cambiaste y por qué, en tres líneas como máximo.

## Entrega
El diagnóstico corto y el prompt final en un bloque listo para copiar.
