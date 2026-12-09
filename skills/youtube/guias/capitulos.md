# Capítulos

```bash
python3 herramientas/capitulos.py transcripcion.srt --cantidad 8
```

## Las reglas, que no son opcionales

Si una lista rompe cualquiera de estas, YouTube no la convierte en capítulos y el bloque queda en la
descripción sin hacer nada:

- El primero tiene que ser **0:00**.
- Tiene que haber **al menos tres**.
- Cada uno tiene que durar **10 segundos o más**.

La herramienta revisa las tres y avisa cuando la lista no es válida, en vez de dejarte pegarla.

## Retitula cada línea

`capitulos.py` encuentra bien los CORTES: puntúa las pausas reales según cuánto cambia el
vocabulario antes y después. Los títulos que imprime son las palabras del tema y son un borrador.
Un capítulo llamado «Miniaturas Títulos Empaque» es un relleno. Reescribe cada uno como la promesa
de esa sección, con la voz del creador, en tres a cinco palabras.

Los capítulos también sirven para diagnosticar la retención: si una sección no se puede nombrar en
cinco palabras, son dos secciones o es relleno.

Termina con el bloque para copiar y la pregunta: **¿lo publicas o lo cambiamos?**
