---
name: hechos-antes-de-editar
description: "ES: Disciplina de hechos antes de actuar: antes de editar, crear un archivo o correr un comando destructivo, reunir evidencia concreta (quién importa el archivo, qué funciones públicas cambian, forma de los datos, la instrucción textual del usuario). Úsalo en cambios a código compartido, datos o comandos riesgosos, y cuando la calidad importa más que la velocidad. EN: Facts-before-action discipline: before editing, creating a file or running a destructive command, gather concrete evidence (who imports the file, which public functions change, data shape, the user's verbatim instruction). Use for changes to shared code, data or risky commands, and when quality matters more than speed."
---

# Hechos antes de editar

Preguntarle a un modelo «¿cumpliste las reglas?» casi siempre da «sí». Pedirle **hechos
concretos** («lista los archivos que importan este módulo») lo obliga a buscar y leer, y esa
investigación cambia el resultado. En pruebas A/B de ECC, pedir hechos subió la calidad del diseño
en más de 2 puntos de 10 con el mismo agente y la misma tarea.

## Antes de la primera edición de un archivo de código
Presenta, con búsquedas reales (`git grep`, `rg`, Glob/Grep):
1. Todos los archivos que importan o usan este archivo.
2. Las funciones, clases o tipos públicos que cambian.
3. Si el archivo lee o escribe datos: nombres de campos, estructura y formato de fechas (con valores
   inventados o tapados, nunca datos reales de producción).
4. La instrucción actual del usuario, citada textual.

Si el cambio no toca nada público, basta con los lugares del mismo archivo o módulo que dependen
del comportamiento que cambia.

## Antes de crear un archivo nuevo
1. Qué archivo y qué línea lo va a usar.
2. Que no existe ya un archivo que haga lo mismo (búscalo).
3. Forma de los datos, si maneja datos.
4. La instrucción del usuario, textual.

## Antes de un comando destructivo
1. Qué borra o cambia exactamente, y cuántos elementos.
2. Si se puede deshacer y cómo.
3. La instrucción del usuario que lo pide, textual.

Si la instrucción no pide eso, no se ejecuta (ver skill `modo-cuidado`).

## Lo que no hace falta repetir
- Un archivo ya investigado en la misma sesión.
- Cambios solo de comentarios, espacios o formato.
- Archivos nuevos dentro de una carpeta recién creada para la misma tarea.

## Señales de que se saltó este paso
- «Creo que nadie más usa esta función» sin haber buscado.
- Un archivo nuevo que duplica uno existente.
- Un campo de datos con un nombre que no existe en el esquema real.
