---
name: herramientas-de-agentes
description: "ES: Diseño de las herramientas y acciones de un agente (nombres, descripciones, parámetros, errores y formato de resultados) para que el modelo las use bien y complete más tareas. Úsalo al crear o revisar las herramientas de Igor, un servidor MCP o cualquier agente. EN: Designing an agent's tools and actions (names, descriptions, parameters, errors and result format) so the model uses them well and completes more tasks. Use when creating or reviewing tools for Igor, an MCP server or any agent."
---

# Herramientas de agentes

El modelo solo sabe de una herramienta lo que dicen su nombre, su descripción y sus errores.

## Pocas y claras
- Menos herramientas, cada una con un propósito. Diez herramientas parecidas confunden más que tres
  bien hechas.
- Nombres de verbo + objeto: `buscar_cliente`, `crear_factura`. Sin abreviaturas raras.
- Si dos herramientas se confunden seguido, júntalas o renómbralas.

## Descripciones
- Qué hace, **cuándo usarla** y cuándo no.
- Qué devuelve y en qué unidades.
- Un ejemplo de llamada si los parámetros no son obvios.

## Parámetros
- Tipos estrictos (esquema JSON) y enums cuando hay opciones fijas.
- Valores por defecto sensatos; obligatorios solo los necesarios.
- Nada de pasar código o SQL libre si se puede evitar.

## Errores que enseñan
Un error dice qué pasó **y qué hacer**: «cliente no encontrado; usa `buscar_cliente` con el RUT»
en vez de «error 404». El modelo se corrige solo con buenos errores.

## Resultados
- Cortos y estructurados (JSON con los campos útiles), no volcados enormes.
- Paginados o resumidos cuando pueden ser largos, con forma de pedir más.
- Marcados como contenido no confiable si vienen de afuera (ver `seguridad-agentes`).

## Acciones con efectos
Las que escriben, pagan, envían o borran: confirmación humana o un modo de prueba (`--dry-run`),
y registro de quién pidió qué.

## Cómo saber si mejoró
Mide con tareas reales antes y después del cambio (skill `evaluaciones`): tasa de éxito, llamadas
mal hechas y tokens por tarea.
