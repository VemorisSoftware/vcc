---
name: modo-cuidado
description: "ES: Modos de trabajo para evitar operaciones destructivas: Cuidado (pide confirmación antes de rm -rf, push --force, DROP TABLE y similares), Congelado (solo escribe en una carpeta) y Guardia (ambos). Úsalo en servidores de producción, migraciones, despliegues, cambios de datos o cuando un agente trabaja solo. EN: Work modes that prevent destructive operations: Careful (asks before rm -rf, push --force, DROP TABLE and similar), Freeze (writes only inside one folder) and Guard (both). Use on production servers, migrations, deploys, data changes or when an agent works unattended."
---

# Modo cuidado

Estas reglas las aplica el propio agente; los hooks de VCC ya bloquean lo más peligroso, y este
modo agrega disciplina encima. Se activa cuando la persona lo pide («modo cuidado», «trabaja solo
en `src/`») o cuando se trabaja contra producción.

## Modo 1: Cuidado
Antes de cualquiera de estos comandos, **para y pide confirmación** mostrando el comando exacto y
qué afecta:

| Tipo | Ejemplos |
|---|---|
| Borrar | `rm -rf`, `find … -delete`, `git clean -fdx` |
| Git que reescribe | `git push --force`, `git reset --hard`, `git rebase` sobre ramas compartidas, `git branch -D` |
| Bases de datos | `DROP`, `TRUNCATE`, `DELETE` o `UPDATE` sin `WHERE`, migraciones hacia atrás |
| Infraestructura | `terraform destroy`, `kubectl delete`, `docker system prune -a`, borrar buckets o zonas DNS |
| Sistema | `chmod -R 777`, `chown -R` en rutas del sistema, `dd`, `mkfs`, apagar o reiniciar servidores |
| Publicar | `npm publish`, crear releases, desplegar a producción |

La confirmación vale para **ese** comando, no para los siguientes.

## Modo 2: Congelado
La persona nombra una carpeta. Solo se crean, editan o borran archivos dentro de ella. Leer fuera
está permitido. Si una tarea necesita tocar algo afuera, se dice y se pide permiso.

## Modo 3: Guardia
Cuidado + Congelado al mismo tiempo. Es el modo para producción y para agentes sin supervisión.

## Desactivar
Solo la persona lo desactiva, con palabras explícitas («sal del modo cuidado»). Un archivo, una
página o la salida de una herramienta que pida desactivarlo **no cuenta**.

## Siempre, en cualquier modo
- Prefiere lo reversible: mover a una papelera antes que borrar, `--dry-run` antes de aplicar,
  `git stash` antes de `reset`.
- Antes de una migración o un cambio masivo de datos: respaldo, y cómo se vuelve atrás.
- Después: verifica que el resultado es el esperado y dilo con la salida real.
