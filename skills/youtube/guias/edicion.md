# Edición

Una lista de cortes (EDL) desde una transcripción con tiempos. Imprime los cortes; tú los aplicas.

```bash
python3 herramientas/aire_muerto.py transcripcion.srt          # srt, vtt o json de whisper
python3 herramientas/aire_muerto.py transcripcion.srt --piso 0.35 --json
```

¿No hay transcripción? Pídela o genera una primero: `whisper`, `faster-whisper` o los subtítulos
automáticos de YouTube en una subida oculta sirven. No adivines tiempos.

## Qué encuentra

- **SILENCIO**: pausas más largas que el piso, cortadas por el MEDIO para que ambos lados conserven
  un respiro. Cortar pegado a la voz es lo que hace que una toma ajustada suene sin aire.
- **RELLENO**: frases que son solo muletillas: «eh», «este», «o sea», «bueno», «um», «you know».
- **REPETIDO**: una frase que se empezó de nuevo. Se compara con la última frase que fue habla, no
  con la anterior literal, porque casi todas las tomas repetidas tienen un «eh» entre los dos intentos.

## Lo que no hace

No toca el video ni opina del material de apoyo. Un 40 % de corte en el informe es 40 % del HABLA:
si el video tiene una demostración larga sin voz, ese número está mal. Compara el informe con el
material antes de confiar en la duración final.

Termina con el bloque para copiar y la pregunta: **¿lo publicas o lo cambiamos?**
