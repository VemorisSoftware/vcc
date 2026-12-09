---
name: evaluaciones
description: "ES: Desarrollo guiado por evaluaciones para trabajo con IA: definir antes de programar qué debe lograr (capacidad) y qué no se puede romper (regresión), calificar con código, con un modelo o con una persona, y medir pass@k y pass^k. Úsalo al construir funciones con LLM, agentes o prompts, o al cambiar algo que debería seguir funcionando igual. EN: Eval-driven development for AI work: define before coding what it must achieve (capability) and what must not break (regression), grade with code, a model or a human, and measure pass@k and pass^k. Use when building LLM features, agents or prompts, or changing something that must keep working."
---

# Evaluaciones

Con IA, «funcionó una vez» no significa nada. Las evaluaciones son las pruebas de este mundo.

## Dos tipos
- **Capacidad:** lo nuevo que tiene que lograr («extrae el RUT de 20 facturas distintas»).
- **Regresión:** lo que ya funcionaba y no se puede romper.

## Calificadores, del más confiable al menos
1. **Código:** comparación exacta, JSON válido, una prueba que pasa, una expresión regular. Úsalo
   siempre que se pueda.
2. **Modelo:** otro LLM con una rúbrica escrita para lo que el código no puede juzgar (tono,
   claridad). Calíbralo contra algunos casos calificados por una persona.
3. **Persona:** para lo subjetivo o lo crítico. Caro: úsalo en una muestra.

## Métricas
- **pass@k:** acierta al menos una vez en k intentos. Sirve si se puede reintentar.
- **pass^k:** acierta las k veces. Sirve si tiene que ser confiable siempre (lo normal en producción).
- Además: costo y tiempo por caso.

## Flujo
1. **Definir antes de programar:** de 10 a 50 casos con entrada, resultado esperado y calificador.
   Guárdalos en `evals/<funcion>/casos.jsonl`.
2. **Línea base** con la versión actual.
3. **Cambiar** prompt, modelo o código.
4. **Evaluar** con k = 3 o más, y comparar.
5. **Informe:** tabla antes/después y los casos que empeoraron (aunque el promedio suba).

## Errores comunes
- Pocos casos y todos fáciles.
- Casos sacados del mismo ejemplo que se usó para escribir el prompt.
- Calificador modelo sin calibrar.
- Mirar solo el promedio y no los casos que se rompieron.
