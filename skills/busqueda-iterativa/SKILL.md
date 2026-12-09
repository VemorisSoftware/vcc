---
name: busqueda-iterativa
description: "ES: Búsqueda de contexto en varias pasadas para que un subagente o una tarea tenga justo la información que necesita: buscar amplio, leer lo relevante, refinar y parar cuando alcanza. Úsalo cuando un subagente arranca sin contexto suficiente o hay que entender una parte grande del código sin leerlo entero. EN: Multi-pass context retrieval so a subagent or task gets exactly the information it needs: search wide, read what matters, refine and stop when enough. Use when a subagent starts without enough context or a large part of the code must be understood without reading all of it."
---

# Búsqueda iterativa

Un subagente empieza sin saber lo que tú sabes. Darle todo el repo es caro; darle muy poco hace que
adivine.

## Pasadas
1. **Amplia:** nombres de archivos, símbolos y palabras clave (`rg -l`, Glob). Solo rutas, no contenido.
2. **Selección:** elige de 3 a 8 archivos candidatos por relevancia.
3. **Lectura dirigida:** lee solo las funciones o secciones relevantes, no archivos enteros.
4. **Refinar:** lo leído trae nombres nuevos (otra función, un tipo, una configuración). Busca esos.
5. **Parar** cuando puedas responder: ¿dónde se hace?, ¿quién lo llama?, ¿qué datos usa?, ¿qué lo
   prueba?

Máximo de 4 a 5 pasadas; si no alcanza, el problema está mal definido: vuelve a preguntar.

## Qué pasarle al subagente
Un paquete corto:
- El objetivo en una frase.
- Archivos y líneas clave, con una línea de por qué importa cada uno.
- Decisiones y restricciones ya tomadas.
- Lo que **no** debe tocar.
- Cómo verificar su trabajo.

## Señales de contexto insuficiente
El subagente pregunta cosas que ya sabías, inventa nombres de funciones o crea archivos que ya
existen. Dale el paquete, no más tokens.
