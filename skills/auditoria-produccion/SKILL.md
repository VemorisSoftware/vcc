---
name: auditoria-produccion
description: "ES: Auditoría de preparación para producción con evidencia local, sin enviar el código a servicios externos: seguridad y permisos, integridad de datos, pagos y webhooks, operación y experiencia de usuario, con puntaje y bloqueos. Úsalo antes de lanzar, después de unir un cambio grande o cuando pregunten qué se rompe en producción. EN: Production-readiness audit from local evidence, without sending code to external services: security and auth, data integrity, payments and webhooks, operations and user experience, with a score and blockers. Use before launch, after merging a big change or when asked what breaks in production."
---

# Auditoría de producción

Responde «¿qué se rompe en producción?» con evidencia del repo, no con impresiones. No sirve para
revisar un PR pequeño (usa `listo-para-pr`) ni reemplaza una auditoría de seguridad externa.

## Evidencia que se junta primero
- Cómo se instala y arranca desde cero (README, `package.json`, `Makefile`, Dockerfile).
- Estado del CI y de las pruebas, con la salida real.
- Variables de entorno requeridas y dónde se validan.
- Migraciones, rutas públicas y de administración, webhooks y trabajos en segundo plano.
- Cómo se despliega y cómo se vuelve atrás.

Lo que no se pueda verificar se marca **sin verificar**, no se supone.

## Los cinco lentes
**Seguridad y permisos**
- ¿Rutas públicas, de API y de administración separadas?
- ¿Permisos verificados en el servidor?
- ¿Secretos fuera del código del cliente, de los logs y del repo?
- ¿Límites de uso, CSRF, CORS y validación de archivos donde hacen falta?
- Si hay IA o agentes: ¿defensa contra inyección de prompts y abuso de herramientas?

**Datos**
- ¿Las migraciones corren hacia adelante y tienen plan de vuelta?
- ¿Migraciones destructivas y cargas masivas por etapas?
- ¿Reintentos idempotentes en escrituras, trabajos y webhooks?

**Pagos y webhooks**
- ¿Firma verificada antes de leer el contenido?
- ¿Idempotentes ante duplicados, reenvíos y desorden?
- ¿Claves de prueba y de producción separadas?

**Operación**
- ¿Arranca desde un clon limpio con los comandos documentados?
- ¿Variables de entorno validadas al iniciar?
- ¿Hay un chequeo de salud que pruebe que las dependencias responden?
- ¿Despliegue, vuelta atrás y responsable de incidentes documentados?
- ¿Logs útiles sin secretos ni datos personales?

**Experiencia**
- ¿Los caminos críticos funcionan en escritorio y celular?
- ¿Estados de carga, vacío, error y sin permiso que explican qué pasó?
- ¿Hay una forma de recuperarse cuando falla algo crítico?

## Puntaje
| Banda | Puntaje | Significa |
|---|---|---|
| Bloqueado | 0–49 | No se lanza hasta arreglar lo principal |
| Riesgoso | 50–69 | Solo a pocos usuarios o en beta interna |
| Lanzable con reservas | 70–84 | Se lanza si los dueños aceptan los riesgos listados |
| Sólido | 85–100 | Sin bloqueos visibles con la evidencia disponible |

**Máximo 69** si: falta autenticación o permisos sobre datos sensibles, los webhooks de pago no son
idempotentes, las migraciones no se pueden correr con seguridad, hay secretos expuestos o no hay
forma de volver atrás un cambio de alto impacto.
**Máximo 84** si el CI no está en verde o el camino crítico no se probó de punta a punta.

## Qué entregar
1. Puntaje y banda, con el motivo de cualquier tope.
2. Los tres riesgos principales: evidencia, impacto y arreglo.
3. Lo que quedó sin verificar.
4. Lo que ya está bien, para no romperlo.
