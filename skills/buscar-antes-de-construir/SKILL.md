---
name: buscar-antes-de-construir
description: "ES: Investigar antes de programar: buscar en npm, PyPI, crates, servidores MCP, skills y GitHub si ya existe una herramienta, y decidir entre adoptar, extender, combinar o construir. Úsalo al empezar una función, agregar una dependencia o integración, o antes de escribir una utilidad que probablemente ya existe. EN: Research before coding: search npm, PyPI, crates, MCP servers, skills and GitHub for an existing tool, then decide to adopt, extend, compose or build. Use when starting a feature, adding a dependency or integration, or before writing a utility that likely exists."
---

# Buscar antes de construir

Escribir desde cero algo que ya existe y está mantenido es tiempo perdido y código extra que cuidar.
Pero adoptar una dependencia mala es peor. Esta skill decide con evidencia.

## Pasos
1. **Define la necesidad en una frase**, con lo mínimo que debe hacer.
2. **Busca** en el ecosistema del proyecto: npm, PyPI, crates.io, Go modules, el registro de
   C-Forge (`pkg.c-forge.org`), servidores MCP, skills de VCC y GitHub. Revisa primero la biblioteca
   estándar del lenguaje y las dependencias que el proyecto **ya tiene**.
3. **Evalúa** cada candidato:
   - Licencia (MIT, Apache, BSD: sí; GPL/AGPL: consultar antes).
   - Mantenimiento: último lanzamiento, issues respondidos, más de un mantenedor.
   - Tamaño y dependencias que arrastra.
   - Historial de seguridad (avisos en `npm audit`, OSV, GitHub Advisories).
4. **Decide** con la tabla y dilo con el motivo.

| Señal | Decisión |
|---|---|
| Hace exactamente lo que se necesita, mantenido, licencia permisiva | **Adoptar** |
| Hace la mayor parte, buena base | **Extender** con una capa delgada propia |
| Varias opciones chicas que cubren partes | **Combinar** dos o tres |
| Nada sirve, o lo necesario son 20 líneas | **Construir**, usando lo aprendido al buscar |

## Reglas
- Para algo de 20 líneas sin casos difíciles, construir suele ganar: menos dependencias.
- Para criptografía, análisis de formatos complejos, zonas horarias o parsers: **adoptar** algo
  probado casi siempre gana.
- Si el proyecto es de Vemoris y prefiere herramientas propias (por ejemplo, C-Forge), dilo y
  pregunta antes de agregar una dependencia externa.
- Nunca instales algo solo porque apareció primero en la búsqueda.

## Qué entregar
La necesidad, los candidatos revisados (nombre, licencia, último lanzamiento, tamaño) y la
decisión con su motivo, antes de escribir código.
