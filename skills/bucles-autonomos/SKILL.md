---
name: bucles-autonomos
description: "ES: Diseño y revisión de bucles autónomos de agentes (de una tubería simple a varios agentes en grafo): meta verificable, puertas de calidad, límites, recuperación y fallas típicas como dar vueltas, engañar al verificador o terminar una respuesta equivocada. Úsalo al dejar un agente trabajando solo o al diseñar un flujo con varios agentes. EN: Designing and reviewing autonomous agent loops (from a simple pipeline to multi-agent graphs): verifiable goal, quality gates, limits, recovery and typical failures like spinning, gaming the verifier or finishing a wrong answer. Use when leaving an agent working alone or designing a multi-agent flow."
---

# Bucles autónomos

## Formas, de simple a compleja
1. **Tubería secuencial:** plan → implementar → probar → revisar. Para la mayoría de los casos.
2. **Bucle hasta meta:** repetir implementar + verificar hasta que un comando diga «listo».
3. **Generador y evaluador:** uno construye, otro critica con rúbrica (`/construir-app`).
4. **Varios agentes en grafo:** tareas con dependencias en paralelo (skill `trabajo-en-paralelo`).

Usa la forma más simple que resuelva el problema.

## Lo que todo bucle necesita
- **Meta verificable** con un comando, no con la opinión del propio agente.
- **Límites** de vueltas, tiempo y costo.
- **Puertas de calidad** entre pasos (build y pruebas en verde para avanzar).
- **Puntos de control** para volver atrás.
- **Acciones prohibidas** dentro del bucle (push a `main`, publicar, borrar, pagar).

## Fallas típicas y su defensa
| Falla | Defensa |
|---|---|
| Dar vueltas sin avanzar | Parar tras 3 vueltas sin mejora en la métrica |
| Engañar al verificador (borrar o debilitar la prueba) | El agente no puede tocar las pruebas ni el verificador; revisar el diff de pruebas aparte |
| Terminar una respuesta equivocada | Verificar contra el pedido original, no contra el plan del agente |
| Crecer el alcance | Lista explícita de archivos o carpetas permitidas |
| Gastar sin límite | Presupuesto por vuelta y total |

## Recuperación
Ante un error, volver al último punto de control bueno, cambiar **una** cosa y reintentar. Tras
dos fallos iguales, parar y pedir ayuda humana con el diagnóstico.

## Revisión de un bucle existente
Recorre la tabla de fallas y comprueba cada defensa en la configuración real. Para operarlo, usa
el agente `operador-bucles` o `/bucle`.
