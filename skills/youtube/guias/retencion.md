# Retención

El gráfico de retención es la única opinión honesta que da YouTube. Casi nadie lo exporta.

```bash
python3 herramientas/retencion.py retencion.csv --duracion 600
python3 herramientas/retencion.py retencion.csv --transcripcion transcripcion.srt
```

Cómo sacar el archivo: Studio → un video → Estadísticas → Interacción → gráfico de retención de la
audiencia → icono de descarga → «Retención de la audiencia».

## Tres problemas distintos

- **FUGA DEL GANCHO**: lo que se pierde en los primeros 30 segundos. Menos de 25 % es sano. Siempre
  es lo primero que se arregla, y siempre está en los primeros 15 segundos del guion, nunca en la
  edición.
- **CAÍDAS**: bajadas bruscas puntuales. Una caída es un momento: un cambio de tema sin aviso, un
  auspicio, una introducción larga. Con `--transcripcion` la herramienta imprime qué se decía en ese
  momento, que es lo que vuelve útil el informe.
- **DESLIZ**: la pérdida constante en el medio. Un desliz parejo es ritmo, y se arregla cortando,
  no reescribiendo.

## Qué entregar

Nombra la fuga más grande y un solo cambio para ella, no una lista de cinco. El resto, solo si lo
piden. Si el gancho está sano y el desliz es parejo, di que el video está bien y que el problema es
el empaque: manda a `guias/empaque.md`.

Termina con el bloque para copiar y la pregunta: **¿lo publicas o lo cambiamos?**
