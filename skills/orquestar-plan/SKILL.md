---
name: orquestar-plan
description: "ES: Lee un plan o PRD, lo divide en pasos, clasifica cada uno (función, arreglo, prueba, seguridad, documentación) y entrega para cada paso el comando de VCC listo para pegar, con su alcance y dependencias. Úsalo para ejecutar un plan largo paso a paso o repartirlo entre sesiones o agentes. EN: Reads a plan or PRD, splits it into steps, classifies each (feature, fix, test, security, docs) and outputs for each step the paste-ready VCC command with its scope and dependencies. Use to execute a long plan step by step or split it across sessions or agents."
---

# Orquestar un plan

## Fases
1. **Leer el plan** completo (`docs/plan-*.md`, un PRD o lo que entregó `/planificar`).
2. **Dividir** en pasos que se puedan verificar solos. Un paso demasiado grande se divide de nuevo.
3. **Clasificar** cada paso y elegir el comando:

| Tipo de paso | Comando de VCC |
|---|---|
| Función nueva | `/nueva-funcion` |
| Arreglo de un bug | `/depurar` |
| Build roto | `/arreglar-build` |
| Pruebas que faltan | `/cobertura` |
| Limpieza sin cambiar comportamiento | `/refactorizar` |
| Seguridad | `/revisar` con `revisor-seguridad` |
| Documentación | `/actualizar-docs` |
| Verificación final | `/puerta-calidad` |

4. **Escribir la descripción de cada paso** de forma que el comando tenga todo: objetivo, archivos o
   carpetas, criterio de éxito y lo que no se toca. Conserva el identificador del paso del plan.
5. **Marcar dependencias:** un paso que depende de otro sin terminar queda como **bloqueado**.

## Entrega
```
## Paso 1 — <título> (listo)
/nueva-funcion <descripción con alcance y criterio de éxito>

## Paso 2 — <título> (bloqueado por el paso 1)
…
```

## Revisión antes de entregar
- ¿Cada paso cabe en el comando elegido?
- ¿Algún paso toca los mismos archivos que otro que podría correr en paralelo?
- ¿Hay pasos irreversibles (migraciones, despliegues)? Márcalos para confirmación humana.
