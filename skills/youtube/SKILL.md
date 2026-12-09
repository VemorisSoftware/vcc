---
name: youtube
description: "ES: Manejo de un canal de YouTube en 11 tareas: guion con gancho puntuado, título y miniatura, retención, cortes de edición, Shorts desde un video largo, capítulos, descripción y SEO, comentarios, plan semanal, auditoría del canal y qué funciona en el nicho. Incluye herramientas que corren (Python, español e inglés). Úsalo para cualquier trabajo de un canal de YouTube. EN: Running a YouTube channel in 11 tasks: script with a scored hook, title and thumbnail, retention, edit cuts, Shorts from a long video, chapters, description and SEO, comments, weekly plan, channel audit and what works in the niche. Includes runnable tools (Python, Spanish and English). Use for any YouTube channel work."
---

# YouTube

Once tareas para llevar un canal. Cada una tiene su guía en `guias/` y varias usan herramientas
de `herramientas/` que **corren de verdad** (Python 3, sin dependencias, entienden español e
inglés). Úsalas en vez de calcular a ojo.

Las rutas son relativas a la carpeta de esta skill. Ejemplo:
`python3 <carpeta de la skill>/herramientas/gancho.py --gancho "tu primera frase"`

## Qué guía leer

| Lo que pide la persona | Guía | Herramienta |
|---|---|---|
| Guion, gancho, «qué digo al empezar» | `guias/guion.md` | `gancho.py` + `ganchos.json` |
| Título, miniatura, CTR bajo | `guias/empaque.md` | `titulo.py` |
| «La gente deja de mirar», CSV de retención | `guias/retencion.md` | `retencion.py` |
| Cortar silencios, muletillas, tomas repetidas | `guias/edicion.md` | `aire_muerto.py` |
| Sacar Shorts de un video largo | `guias/shorts.md` | `gancho.py` |
| Capítulos o marcas de tiempo | `guias/capitulos.md` | `capitulos.py` |
| Descripción, etiquetas, SEO | `guias/seo.md` | — |
| Responder comentarios | `guias/comentarios.md` | — |
| Plan de la semana o del mes | `guias/plan.md` | — |
| Auditar el canal, «por qué no crece» | `guias/auditoria.md` | `titulo.py`, `gancho.py` |
| Qué funciona en el nicho, competencia | `guias/tendencias.md` | `tendencias.py` |

Lee solo la guía que corresponde. Si el pedido toca varias, empieza por la que más pesa.

## Reglas para todas las tareas

1. **La voz del creador.** Antes de escribir, lee `~/.claude/youtube/voz.md`. Si no existe, pide
   **tres videos suyos**, léelos o transcríbelos, deduce cómo habla y crea el archivo con la
   plantilla `plantillas/voz.md`. Un guion con una voz que no es la suya es peor que no tener
   guion, porque lo tiene que decir en voz alta.
2. **No inventes nada.** Ni números, ni resultados, ni fuentes. Si una cifra ayudaría y no la
   tienes, pídela o escribe la frase sin ella.
3. **El idioma del canal.** Escribe en el idioma del video. Las herramientas entienden español e
   inglés.
4. **Una sola cosa primero.** Cuando hay muchos problemas, entrega el más importante y qué hacer
   esta semana. La lista larga, solo si la piden.
5. **Nada se publica solo.** Estas tareas escriben; la persona publica. Cada entrega termina con un
   bloque listo para copiar y con la pregunta: **¿lo publicas o lo cambiamos?**

## Lo que no hace

- No sube videos, no cambia títulos en YouTube y no responde comentarios por su cuenta.
- No toca archivos de video: entrega listas de cortes con tiempos para aplicar en el editor.
- No entra con sesiones ni contraseñas a YouTube. Para investigar, solo páginas públicas.

## Origen

Adaptado de [youtube-agent-skill](https://github.com/Jakeschincariol/youtube-agent-skill) de Jake
Schincariol (MIT): traducido al español, con las herramientas en los dos idiomas. Ver
`AVISO-TERCEROS.md`.
