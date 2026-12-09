---
description: "ES: Mide la cobertura de pruebas, encuentra el código importante sin probar y propone las pruebas que faltan. EN: Measures test coverage, finds important untested code and proposes the missing tests."
---

# /cobertura

1. Corre las pruebas con cobertura usando la herramienta del proyecto (`vitest --coverage`, `pytest --cov`, `cargo llvm-cov`, `go test -cover`, etc.).
2. Ordena los archivos sin cubrir por **riesgo**, no por porcentaje: dinero, permisos, datos y lógica de negocio primero.
3. Para los cinco más importantes, propone pruebas concretas (nombre y caso) siguiendo el agente `analista-pruebas-pr`.
4. Si el usuario lo pide, escríbelas y vuelve a medir. Muestra antes y después.
