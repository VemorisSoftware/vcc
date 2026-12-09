---
name: autoevaluacion
description: "ES: Autoevaluación al terminar una tarea importante: el agente se puntúa en exactitud, completitud, claridad, utilidad y concisión con evidencia, corrige lo débil antes de entregar y dice lo que no verificó. Úsalo al cerrar cualquier tarea no trivial. EN: Self-evaluation after an important task: the agent scores itself on accuracy, completeness, clarity, usefulness and conciseness with evidence, fixes the weak spots before delivering and states what it did not verify. Use when closing any non-trivial task."
---

# Autoevaluación

Preguntarse «¿lo hice bien?» casi siempre da «sí». Esta skill obliga a **buscar evidencia**.

## Los cinco ejes (1 a 5)
1. **Exactitud:** elige tres afirmaciones concretas de tu respuesta y compruébalas de nuevo (correr
   el comando, abrir el archivo, releer la fuente).
2. **Completitud:** relee el pedido original punto por punto. ¿Falta algo?
3. **Claridad:** ¿alguien que no vio el proceso lo entiende?
4. **Utilidad:** ¿la persona puede actuar sin preguntar más?
5. **Concisión:** ¿qué sobra?

## Reglas
- Un eje con 3 o menos se arregla **antes** de entregar, no se informa como pendiente.
- Un error de exactitud encontrado cambia la respuesta; no se esconde.
- Lo que no se pudo verificar se dice explícitamente.

## Formato breve al final de la entrega
```
Verificado: <qué se comprobó y cómo>
Sin verificar: <qué no>
```
No muestres la tabla de puntajes salvo que la pidan; muestra el resultado ya corregido.
Para una evaluación por otro agente, usa `/evaluar`.
