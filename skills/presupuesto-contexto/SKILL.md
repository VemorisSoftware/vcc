---
name: presupuesto-contexto
description: "ES: Cuidar la ventana de contexto en sesiones largas: cuánto se está usando, qué ocupa espacio sin aportar, cuándo compactar en un buen momento y cómo ajustar el largo de la respuesta. Úsalo en sesiones largas, cuando el agente empieza a olvidar cosas o antes de una tarea grande. EN: Managing the context window in long sessions: how much is used, what takes space without helping, when to compact at a good moment and how to size the answer. Use in long sessions, when the agent starts forgetting things or before a big task."
---

# Presupuesto de contexto

## Medir
Usa el medidor de Claude Code (`/context`) o la barra de estado de VCC. No adivines por el largo
de la conversación.

## Qué ocupa espacio sin aportar
- Archivos leídos enteros cuando bastaba un fragmento.
- Salidas largas de comandos (logs, listados) que ya no importan.
- Demasiados servidores MCP, skills o reglas cargados siempre.
- Un `CLAUDE.md` que creció con cosas viejas.

## Compactar en el momento correcto
Compacta **entre etapas**, no en medio de una:
- Después de investigar y antes de implementar.
- Después de terminar una función y antes de la siguiente.
- Después de depurar algo largo, con la causa ya anotada.

Antes de compactar, guarda lo importante con `/guardar-sesion`: qué se decidió, qué falta y
archivos clave. Después, retoma con `/retomar-sesion`.

## Largo de la respuesta
Si la persona quiere controlar cuánto se extiende una respuesta, ofrece niveles antes de contestar
(corta, media, completa) con una estimación aproximada, y responde al nivel elegido.

## Señales de que el contexto se llenó
El agente repite preguntas ya respondidas, olvida decisiones o archivos, o mezcla tareas. Guarda el
estado, compacta y retoma.
