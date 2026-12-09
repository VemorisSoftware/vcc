---
name: depurar-agentes
description: "ES: Depuración de un agente que falla: capturar lo que pasó, diagnosticar la causa (contexto, herramienta, instrucción o modelo), recuperarse sin empeorar las cosas y dejar un informe. Úsalo cuando un agente se trabó, se equivocó de herramienta, entró en un bucle o dejó el trabajo a medias. EN: Debugging a failing agent: capture what happened, diagnose the cause (context, tool, instruction or model), recover without making things worse and write a report. Use when an agent got stuck, picked the wrong tool, looped or left work half done."
---

# Depurar agentes

## 1. Capturar, antes de tocar nada
- El pedido original, textual.
- La secuencia de herramientas llamadas, con sus entradas y salidas (o el log de la sesión).
- El estado del repo o del sistema: `git status`, `git log -5`, archivos a medio escribir.
- El error exacto.

## 2. Diagnosticar
| Síntoma | Causa típica |
|---|---|
| Repite la misma acción | No ve el resultado, o el resultado no le dice qué cambió |
| Usa la herramienta equivocada | Descripciones parecidas o ambiguas |
| Inventa un resultado | La herramienta falló en silencio o devolvió algo vacío |
| Ignora una instrucción | Instrucción enterrada, contradictoria o demasiado larga |
| Se le olvidó algo de antes | Se compactó o se perdió el contexto |
| Sale del alcance | El pedido no decía qué no tocar |

Confirma la causa con la evidencia capturada, no con la primera idea.

## 3. Recuperarse de forma contenida
- Vuelve al último estado bueno (`git stash`, el último punto de control) antes de reintentar.
- Un solo cambio a la vez: aclarar la instrucción, corregir la herramienta o darle el contexto que
  faltaba.
- Si es destructivo o no se puede deshacer, pide confirmación (skill `modo-cuidado`).

## 4. Informe
```
Qué pasó: …
Causa: … (evidencia: …)
Arreglo aplicado: …
Cómo evitarlo: regla, hook o mejora de herramienta
```
Si la causa se puede repetir, guárdala con `/aprender` o propón un hook con el agente
`analista-conversaciones`.
