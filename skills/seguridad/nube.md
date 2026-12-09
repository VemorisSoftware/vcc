# Seguridad en la nube e infraestructura

## Permisos (IAM)
- Mínimo privilegio: cada servicio y cada persona con solo los permisos que usa.
- Nada de `*` en acciones ni recursos salvo que esté justificado por escrito.
- MFA obligatorio en cuentas raíz y de administración; la cuenta raíz no se usa a diario.
- Credenciales de corta duración (roles, OIDC) en vez de claves fijas.

## Secretos
- En un gestor (Secrets Manager, Vault, secretos de Cloudflare o de GitHub), nunca en el repo ni en la imagen.
- Rotación automática para bases de datos y claves de API cuando el proveedor lo permite.

## Red
- Bases de datos y servicios internos sin IP pública.
- Grupos de seguridad o firewall con la lista mínima de puertos y orígenes; SSH solo con llave y, si se puede, solo desde una IP o una VPN.
- Nada abierto a `0.0.0.0/0` salvo 80/443 del proxy público.

## Registros y monitoreo
- Registro de accesos y cambios de configuración activado y guardado fuera del servidor que vigila.
- Alertas para: inicio de sesión de administrador, cambio de permisos, picos de errores 5xx, gasto inusual.

## CI/CD
- `permissions:` mínimos en cada workflow; `id-token: write` solo donde se usa OIDC.
- Acciones de terceros fijadas por SHA completo, no por etiqueta.
- Workflows de pull requests de forks sin acceso a secretos.
- Ramas protegidas: revisión y checks obligatorios antes de unir a `main`.

## Cloudflare y CDN
- WAF con las reglas administradas (OWASP Core y las de Cloudflare), límites de uso y protección contra bots.
- SSL en modo **Full (strict)**: nunca *Flexible*.
- Origen accesible solo desde Cloudflare (lista de IP de Cloudflare o túnel).
- Tokens de API con el permiso y la zona exactos que necesitan.

## Respaldos y recuperación
- Respaldos automáticos, cifrados y en otra cuenta o región.
- **Prueba de restauración** periódica: un respaldo que nunca se restauró no es un respaldo.
- Objetivo de recuperación escrito: cuánto dato se puede perder (RPO) y cuánto puede estar caído (RTO).

## Errores comunes
| Error | Arreglo |
|---|---|
| Bucket o almacenamiento público | Privado y acceso con URL firmadas o permisos específicos |
| Base de datos con IP pública | Red privada y acceso por el servidor de aplicación |
| Clave de administrador en un workflow | Rol con OIDC y permisos mínimos |
| SSL *Flexible* en Cloudflare | *Full (strict)* con certificado válido en el origen |

## Antes de desplegar
- [ ] Mínimo privilegio revisado
- [ ] Secretos en el gestor, ninguno en el repo
- [ ] Sin servicios internos expuestos
- [ ] Alertas configuradas
- [ ] Workflows con permisos mínimos y acciones fijadas por SHA
- [ ] Restauración de respaldo probada
