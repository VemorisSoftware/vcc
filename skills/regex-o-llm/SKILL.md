---
name: regex-o-llm
description: "ES: Cómo extraer datos de texto estructurado (formularios, facturas, boletas, tablas, preguntas) con una tubería híbrida: expresiones regulares primero, puntaje de confianza y un LLM barato solo para los casos dudosos. Úsalo al decidir entre regex y LLM o cuando procesar todo con un LLM sale caro o lento. EN: How to extract data from structured text (forms, invoices, receipts, tables, questions) with a hybrid pipeline: regex first, confidence scoring and a cheap LLM only for doubtful cases. Use when choosing between regex and an LLM or when running everything through an LLM is costly or slow."
---

# ¿Regex o LLM?

## Decidir
| El texto… | Usa |
|---|---|
| Tiene formato repetido (facturas de un mismo emisor, formularios, exportaciones) | Regex o un parser |
| Varía mucho y es libre (correos, conversaciones) | LLM |
| Es mayormente repetido con excepciones | **Híbrido** |

## Tubería híbrida
1. **Parser con regex** para el caso común. Devuelve el dato y qué reglas coincidieron.
2. **Puntaje de confianza** por dato: ¿coincidieron todos los campos obligatorios?, ¿los valores
   tienen sentido (fechas válidas, RUT con dígito verificador correcto, totales que suman)?
3. **LLM solo para lo de baja confianza**, con el modelo más barato que alcance y salida en JSON
   con esquema.
4. **Validación final** igual para todos: tipos, rangos y reglas de negocio.

En casos reales, la regex resuelve más del 95 % y el costo baja en el mismo orden comparado con
mandar todo al LLM.

## Buenas prácticas
- Empieza con regex aunque sea imperfecta: da una línea base medible.
- Pruebas primero: casos conocidos y luego los raros.
- No modifiques los datos ya extraídos: cada paso devuelve uno nuevo.
- Registra métricas: porcentaje resuelto por regex, llamadas al LLM, errores.

## Errores comunes
- Mandar todo al LLM cuando la regex resuelve casi todo.
- Usar regex para texto libre y muy variable.
- No medir la confianza y esperar que la regex «simplemente funcione».
