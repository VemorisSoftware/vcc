---
name: costos-llm
description: "ES: Reducir el costo de usar modelos de lenguaje en apps propias (como Igor): elegir modelo según la tarea, caché de prompts, presupuesto, reintentos y medición de tokens y gasto. Úsalo al construir algo que llama a la API de Claude u otro LLM, o cuando la cuenta sube. EN: Lowering the cost of using language models in your own apps (like Igor): routing by task, prompt caching, budgets, retries and measuring tokens and spend. Use when building something that calls the Claude API or another LLM, or when the bill grows."
---

# Costos de LLM

## 1. El modelo justo para cada tarea
Clasifica cada llamada: tareas simples (clasificar, extraer, formatear) al modelo más barato;
programación y razonamiento normal al intermedio; lo difícil al más capaz. Sube de modelo solo
cuando el barato falla de forma medida.

## 2. Caché de prompts
- Pon lo fijo **al principio** (instrucciones de sistema, herramientas, documentos de referencia) y
  lo que cambia al final. La caché funciona por prefijo.
- Marca el bloque fijo como cacheable (`cache_control` en la API de Claude).
- No metas fechas, horas ni identificadores aleatorios en el prefijo: rompen la caché.
- Mide el porcentaje de tokens leídos desde caché; si es bajo, algo cambia en el prefijo.

## 3. Menos tokens
- Contexto mínimo: fragmentos relevantes, no archivos enteros.
- Resume historiales largos en vez de reenviarlos completos.
- Límite de tokens de salida acorde a la tarea.
- Pide formatos compactos (JSON con los campos necesarios).

## 4. Presupuesto y límites
- Presupuesto por usuario, por día y total, con corte o aviso al llegar.
- Lotes (Batch API) para trabajos que no son urgentes: cuestan menos.

## 5. Reintentos
Con espera creciente y límite, solo para errores temporales (429, 5xx). Nunca reintentar en bucle
un error de validación: cuesta y no cambia nada.

## 6. Medir
Registra por llamada: modelo, tokens de entrada, de salida y de caché, costo y para qué tarea fue.
Revisa el costo **por tarea resuelta**. Para el gasto de Claude Code en VCC, usa `/costos`.
