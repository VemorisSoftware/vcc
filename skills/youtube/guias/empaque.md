# Título y miniatura

El título y la miniatura son UNA sola unidad. Escribirlos por separado es la razón de que el
empaque falle: la miniatura repite el título y la mitad de lo que hace clic dice lo mismo dos veces.

```bash
python3 herramientas/titulo.py --titulo "..." --miniatura "LA IA LO HIZO"
python3 herramientas/titulo.py titulos.txt      # uno por línea, ordenados
```

## Lo que revisa la herramienta, y por qué

- **60 caracteres** es donde corta la búsqueda en escritorio; **40**, el inicio en el celular. Se
  informan los dos porque fallan distinto: en escritorio se pierde el final; en el celular se puede
  perder el tema.
- **La miniatura no repite el título.** Palabras distintas, misma promesa.
- **Máximo tres palabras en la miniatura.** A tamaño de feed, la cuarta es una mancha gris.
- **Un número, un nombre o una fecha** valen más que cualquier adjetivo.
- **Máximo dos palabras en mayúsculas**, o el título parece spam.

## Escribe diez, quédate con dos

Genera diez títulos, pásalos todos por `titulo.py` y muestra los tres mejores con su puntaje y el
problema concreto de cada uno. Para el ganador, escribe la indicación de la miniatura: la expresión,
el encuadre, las tres palabras y qué tiene que hacer el fondo para mantener el contraste a tamaño
de feed.

Termina con el bloque para copiar y la pregunta: **¿lo publicas o lo cambiamos?**
