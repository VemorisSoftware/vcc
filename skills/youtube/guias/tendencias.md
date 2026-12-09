# Qué funciona en el nicho

Las vistas a secas ordenan el tamaño del canal, no las ideas. Esto ordena por **cuántas veces
superó cada video a la mediana de su propio canal**, que es la única versión de la pregunta que
habla del video.

```bash
python3 herramientas/tendencias.py videos.json --min 2.0
```

## Cómo juntar la entrada

Hacen falta **al menos cuatro videos por canal**, o la mediana no significa nada; la herramienta
omite ese canal y lo avisa. Júntalos como prefiera la persona: `yt-dlp --flat-playlist -J` con la
dirección del canal es lo más rápido; la página pública o una lista a mano también sirven.

```json
[{"canal":"...","titulo":"...","vistas":412000,"url":"...","duracion":613}]
```

**Leer, no raspar.** Solo listados públicos: nunca una sesión iniciada ni las credenciales del
creador.

## Cómo leer el resultado

El múltiplo es la señal. La fórmula es un juicio sobre el TÍTULO comparado con
[las 21 fórmulas](../herramientas/ganchos.json): no explica por qué funcionó el video, y hay que
decirlo al presentarlo.

Qué entregar: los cinco mejores con su múltiplo, la fórmula de cada uno y LA cosa estructural que
comparten. Después, la línea difícil: cuáles podría hacer la persona esta semana, con su voz y con
lo que tiene.

Termina con el bloque para copiar y la pregunta: **¿lo publicas o lo cambiamos?**
