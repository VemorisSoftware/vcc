---
name: doble-revision
description: "ES: Verificación con dos revisores independientes: un resultado solo se entrega si dos revisiones separadas con la misma rúbrica lo aprueban, y si no, se corrige y se vuelve a revisar hasta que pase. Úsalo en entregas críticas: código de seguridad o dinero, documentos legales, datos que se publican o respuestas que no pueden tener errores. EN: Verification with two independent reviewers: an output ships only if two separate reviews with the same rubric approve it; otherwise it is fixed and re-reviewed until it passes. Use for critical deliverables: security or money code, legal documents, published data or answers that cannot have errors."
---

# Doble revisión

Un revisor puede equivocarse. Dos revisores independientes que no se ven entre sí se equivocan
mucho menos en lo mismo.

## 1. Generar
Se produce el resultado normalmente.

## 2. Dos revisiones independientes
- Misma rúbrica, escrita **antes** de revisar: criterios concretos que se pueden comprobar.
- Cada revisor ve el pedido, la rúbrica y el resultado, **pero no la otra revisión**.
- Con subagentes de Claude Code si están disponibles; si no, dos pasadas separadas con el contexto
  limpio entre ellas.
- Cada revisor devuelve: APROBADO o RECHAZADO por criterio, con evidencia.

## 3. Puerta
Se entrega solo si **los dos** aprueban todo. Si uno rechaza, se corrige.

## 4. Corregir hasta aprobar
- Se arreglan los problemas señalados por cualquiera de los dos.
- Se vuelve a revisar con **dos revisiones nuevas**, no con las mismas.
- Máximo 3 rondas; si no converge, se para y se muestra el desacuerdo a la persona.

## Rúbrica útil
- Criterios binarios («todas las cifras tienen fuente», «no hay consultas SQL armadas con texto»),
  no «está bien escrito».
- Entre 5 y 10 criterios.

## Costo
Multiplica el trabajo de revisión por dos o más. Úsalo donde un error cuesta caro, no en todo.
