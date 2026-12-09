---
name: bucle-verificacion
description: "ES: Verificación en seis fases del trabajo de una sesión (build, tipos, lint, pruebas con cobertura, búsqueda de problemas de seguridad y lectura del diff) con un informe APROBADO o RECHAZADO, repitiendo hasta pasar. Úsalo al terminar una función o refactor, antes de un PR o cuando las puertas de calidad tienen que pasar. EN: Six-phase verification of a session's work (build, types, lint, tests with coverage, security grep and diff review) with a PASS or FAIL report, repeating until it passes. Use after a feature or refactor, before a PR or when quality gates must pass."
---

# Bucle de verificación

Complementa `listo-para-pr`: aquí se **repite** hasta que todo pase, y se entrega un informe.
Usa los comandos reales del proyecto; si una fase no aplica, dilo.

## Fases
1. **Build** de producción. Si falla, se arregla antes de seguir.
2. **Tipos**: `tsc --noEmit`, `mypy`, `cargo check`, `cforge check`, etc.
3. **Lint** con la configuración del proyecto, sin desactivar reglas para que pase.
4. **Pruebas** con cobertura. Meta: que las líneas nuevas estén cubiertas; si el proyecto tiene un
   umbral, se respeta.
5. **Seguridad**: busca en el diff secretos (`api_key`, `secret`, `token`, `BEGIN PRIVATE KEY`),
   `console.log`/`print` de depuración, `eval`, consultas SQL armadas con strings y `TODO` nuevos
   sin explicación.
6. **Diff**: léelo completo. ¿Hay cambios que no se pidieron? ¿Archivos sin querer? ¿Pruebas
   desactivadas?

## El bucle
Si una fase falla: arregla la causa (no la prueba), vuelve a correr **desde esa fase** y sigue.
Después de tres intentos fallidos en la misma fase, para y explica qué bloquea en vez de forzarlo.

## Informe
```
VERIFICACIÓN: APROBADO | RECHAZADO
Build      ✓ / ✗  (comando y resultado)
Tipos      ✓ / ✗
Lint       ✓ / ✗
Pruebas    ✓ / ✗  (N de M, cobertura X %)
Seguridad  ✓ / ✗  (hallazgos)
Diff       ✓ / ✗  (archivos, líneas, cambios fuera del pedido)
Pendiente: …
```
Cada ✓ viene con la salida real. «Debería pasar» no es un ✓.
