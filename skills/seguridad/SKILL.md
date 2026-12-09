---
name: seguridad
description: "ES: Prácticas de seguridad para aplicaciones: entrada externa, inyección, sesiones, permisos, secretos, archivos subidos, datos personales y despliegue. Úsalo al construir o revisar funciones sensibles. EN: Application security practices: external input, injection, sessions, permissions, secrets, uploads, personal data and deployment. Use when building or reviewing sensitive features."
---

# Seguridad

## Regla base
Todo lo que viene de afuera es hostil hasta validarlo: body, query, headers, cookies, archivos, webhooks y respuestas de terceros.

## Entrada
- Valida con un esquema en el borde y trabaja con el resultado tipado.
- Limita tamaños: cuerpo, archivos, listas, longitud de strings.
- Rechaza lo inesperado en vez de intentar limpiarlo.

## Inyección
| Destino | Seguro | Peligroso |
|---|---|---|
| SQL | Parámetros (`$1`, `?`) u ORM | Concatenar strings |
| Shell | `execFile(cmd, [args])` | `exec("cmd " + x)` |
| HTML | Escapado del framework | `innerHTML`, `v-html`, `dangerouslySetInnerHTML` |
| Rutas | `resolve` + verificar prefijo | `join(base, entradaUsuario)` sin verificar |
| URLs salientes | Lista permitida de hosts | Pedir cualquier URL que mande el usuario |

## Sesiones y contraseñas
- Contraseñas con argon2id (o bcrypt con costo ≥ 12).
- Cookies `HttpOnly`, `Secure`, `SameSite=Lax` o `Strict`.
- Rota la sesión al iniciar sesión; invalídala al cerrarla.
- Límite de intentos en login y recuperación.

## Permisos
Cada acción verifica en el servidor que *este* usuario puede hacer *esto* sobre *este* recurso. Ocultar un botón no es seguridad.

## Secretos
- Fuera del repo: variables de entorno o gestor de secretos.
- Uno por entorno; rotables sin redeploy de código.
- Si se filtró uno: rotarlo primero, investigar después.

## Archivos subidos
Verifica tipo por contenido (no por extensión), renombra, guarda fuera de la raíz pública, sirve con `Content-Disposition: attachment` si no son imágenes.

## Datos personales
Guarda lo mínimo, define cuánto tiempo, cifra lo sensible, nunca en logs. Considera la Ley 19.628 (Chile) y su actualización, y el RGPD si hay usuarios en Europa.

## XSS
- El framework escapa por defecto; no lo desactives (`innerHTML`, `v-html`, `dangerouslySetInnerHTML`) con datos del usuario.
- Si hay que mostrar HTML de usuarios, límpialo con una biblioteca mantenida (DOMPurify o similar) con lista permitida.
- CSP con `script-src` sin `'unsafe-inline'` ni `'unsafe-eval'`, `object-src 'none'` y `base-uri 'self'`.

## CSRF
- Formularios y acciones que cambian datos: token anti-CSRF o verificación de `Origin` / `Sec-Fetch-Site`.
- `SameSite=Lax` ayuda, pero no reemplaza al token en flujos entre sitios.
- Nunca cambies datos con `GET`.

## Límites de uso
- Por IP y por cuenta en login, registro, recuperación, envío de correos y cualquier endpoint caro.
- Responde `429` con `Retry-After`; registra los rechazos.

## Exposición de datos
- Los errores al cliente no muestran trazas, SQL ni rutas internas.
- Las respuestas devuelven solo los campos necesarios (nada de `select *` hacia el cliente).
- Los logs no guardan contraseñas, tokens, tarjetas ni documentos de identidad.

## Pagos y webhooks
- Verifica la firma del webhook antes de leer el contenido.
- Cada webhook es idempotente: el mismo evento dos veces no cobra ni entrega dos veces.
- Claves de prueba y de producción separadas.

## Dependencias
- Archivo de bloqueo siempre en el repo; en CI, instalación exacta (`npm ci`, `pip install --require-hashes`, `cargo --locked`).
- Auditoría en CI (`npm audit`, `pip-audit`, `cargo audit`) y revisión antes de agregar una dependencia nueva.

## Pruebas de seguridad
Agrega pruebas que demuestren el rechazo: usuario sin permiso → 403, entrada inválida → 400, exceso de intentos → 429, token vencido → 401.

## Despliegue
HTTPS obligatorio, cabeceras (`Content-Security-Policy`, `Strict-Transport-Security`, `X-Content-Type-Options`), CORS solo para orígenes conocidos, dependencias auditadas en CI.

Para la nube (permisos, red, CI/CD, Cloudflare, respaldos) lee `nube.md` en esta carpeta.
