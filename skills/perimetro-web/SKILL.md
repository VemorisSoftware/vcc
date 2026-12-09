---
name: perimetro-web
description: "ES: Auditoría pasiva y no destructiva del perímetro de un sitio o API, ligada al OWASP Top 10:2025: archivos expuestos (.git, .env), CORS, envenenamiento de caché, cabeceras (HSTS, CSP), cookies, robots.txt, llms.txt y security.txt. Úsalo antes de lanzar un dominio o al revisar Cloudflare, Vercel o Nginx. EN: Passive, non-destructive perimeter audit of a site or API mapped to OWASP Top 10:2025: exposed files (.git, .env), CORS, cache poisoning, headers (HSTS, CSP), cookies, robots.txt, llms.txt and security.txt. Use before launching a domain or when reviewing Cloudflare, Vercel or Nginx."
---

# Perímetro web

Revisa lo que cualquiera puede ver desde afuera. Cada hallazgo es una **pista** ligada a una
categoría del OWASP Top 10:2025, no una prueba de que el sitio cumple todo OWASP.

## Lo que esta revisión NO cubre
Permisos por objeto (IDOR), ciclo de sesión, inyección, lógica de negocio y registros internos. Eso
necesita pruebas con usuarios reales y revisión de código (skill `seguridad`).

## Reglas de seguridad
- Solo dominios del usuario o con su permiso explícito.
- Nada destructivo: sin fuerza bruta, sin cargas de ataque, sin llenar formularios.
- Cada `curl` con `--connect-timeout 3 --max-time 5`.
- Archivos temporales en `mktemp -d` con `trap` de limpieza, nunca en rutas fijas de `/tmp`.
- Si encuentras un secreto expuesto, informa **que existe**, nunca su valor.
- Herramientas externas o servicios que reciban el dominio, solo si el usuario lo aprueba.

## 1. Archivos expuestos y CORS (A01 / A02)
- `/.git/HEAD` y `/.git/config`: un `403` en `/.git/` no basta; prueba las rutas directas. Expuesto
  si `HEAD` empieza con `ref: refs/` o `config` tiene `[core]`.
- `/.env`, `/docker-compose.yml`, `/.npmrc`, `/.yarnrc.yml`: expuesto si devuelve `200` con
  líneas `CLAVE=valor`, `services:` o `registry=`. No imprimas el contenido.
- CORS: envía `Origin: https://sonda.invalid`. Si responde ese origen **y**
  `Access-Control-Allow-Credentials: true`, es una pista ALTA.

## 2. Envenenamiento de caché (solo con aislamiento probado)
Antes de enviar `X-Forwarded-Host`, demuestra que la caché separa por la consulta: dos valores
aleatorios `?__cb=` distintos (`openssl rand -hex 8`), uno debe llegar a `HIT` en máximo 3
pedidos y el otro dar `MISS`. Si no se demuestra, **no pruebes en producción**: usa staging.
- MEDIA: `sonda.invalid` aparece en el primer pedido (cabecera `Location` o cuerpo).
- ALTA: el pedido limpio siguiente sale de caché (`HIT`) con `sonda.invalid` adentro.

## 3. Cadena de suministro (A03 / A08)
- `/package.json`, `/package-lock.json`, `/pnpm-lock.yaml`, `/yarn.lock` deben dar `404`/`403`.
- Sin archivos `.js.map` en producción si exponen el código fuente.
- Scripts de CDN de terceros con `integrity="sha384-…"` y `crossorigin="anonymous"`.

## 4. Transporte y navegador (A04 / A05)
- `http://` redirige con `301`/`308` a `https://`.
- `Strict-Transport-Security` con `max-age` de al menos un año. `includeSubDomains` solo si
  **todos** los subdominios tienen HTTPS; `preload` es una decisión aparte (quitarlo tarda meses).
- CSP con `default-src`, `script-src`, `object-src 'none'`, `base-uri 'self'` y
  `frame-ancestors`. Marca `'unsafe-eval'` siempre, y `'unsafe-inline'` salvo que haya nonces o
  hashes con `'strict-dynamic'`.

## 5. Bots, IA y cookies (A06 / A07)
- `robots.txt` con reglas explícitas para `GPTBot`, `ClaudeBot`, `PerplexityBot`,
  `Google-Extended` y `CCBot`, según lo que quiera el dueño. `llms.txt` coherente con el sitio.
- No confíes en el `User-Agent`: los bots reales se verifican con DNS inverso confirmado.
- Cookies de sesión con `HttpOnly` y `Secure`; `SameSite=Lax` o `Strict` salvo que se necesite
  `None` (y entonces con token anti-CSRF). Las persistentes con `Max-Age` acotado.

## 6. Errores y política de divulgación (A09 / A10)
- Una ruta inexistente (`/api/__sonda_404_<aleatorio>`) devuelve un error limpio, sin trazas,
  SQL ni versiones.
- `/.well-known/security.txt` según RFC 9116, con `Contact:` y un `Expires:` vigente.

## Qué entregar
Una tabla: hallazgo, categoría OWASP, prioridad (ALTA, MEDIA, BAJA), evidencia sin datos sensibles
y arreglo concreto (regla de Cloudflare, cabecera de Nginx o `_headers`, middleware). Primero lo
que se arregla hoy.
