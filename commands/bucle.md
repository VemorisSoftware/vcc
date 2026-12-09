---
description: "ES: Arranca un bucle autónomo hacia una meta verificable (por ejemplo, todas las pruebas en verde) con límites de vueltas, tiempo y costo, siguiendo al agente operador-bucles. EN: Starts an autonomous loop toward a verifiable goal (for example, all tests green) with round, time and cost limits, following the operador-bucles agent."
---

# /bucle

Argumento: la meta, en palabras.

1. Convierte la meta en un **comando que diga si se cumplió**. Muéstralo y pide confirmación.
2. Acuerda los límites: vueltas (por defecto 10), tiempo y costo.
3. Sigue al agente `operador-bucles`: punto de control por vuelta, registro del avance y parada ante estancamiento.
4. Prohibido dentro del bucle: push a `main`, publicar, borrar datos o gastar dinero.
5. Al terminar, entrega el resumen y el estado final del comando de verificación.
