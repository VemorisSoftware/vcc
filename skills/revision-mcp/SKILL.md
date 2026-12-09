---
name: revision-mcp
description: "ES: Revisión estática de la configuración de servidores MCP del repo (.mcp.json, Claude, Cursor, VS Code, Windsurf) para encontrar paquetes sin versión fija, sin ejecutar ningún servidor. Úsalo antes de aprobar un MCP nuevo o en CI. EN: Static review of repo MCP server configuration (.mcp.json, Claude, Cursor, VS Code, Windsurf) to find unpinned packages, without running any server. Use before approving a new MCP or in CI."
---

# Revisión de MCP

Un servidor MCP corre con tus permisos. Si su versión puede cambiar sola, lo que apruebas hoy no es
lo que corre mañana.

## Límite de la revisión
- **Solo lee archivos.** Nunca ejecuta `npx`, `uvx`, `docker` ni ningún comando de la configuración.
- Solo configuración del repo: `.mcp.json`, `.claude/settings.json`, `.cursor/mcp.json`,
  `.vscode/mcp.json`, `.windsurf/`. Si piden revisar la configuración global del usuario, se dice y
  se pide permiso.
- Una revisión limpia **no** significa que el MCP sea seguro: solo que su versión está fija.

## Cómo clasificar cada servidor
| Forma | Clasificación |
|---|---|
| `npx paquete`, `paquete@latest`, `@^1.2`, `@~1.2` | **Móvil**: puede cambiar sin aviso |
| `npx paquete@1.2.3` | Versión fija (la etiqueta del registro aún puede cambiar de dueño) |
| `uvx paquete==1.2.3`, `pip … --require-hashes` | Fija |
| `docker run imagen:latest` o sin etiqueta | Móvil |
| `docker run imagen@sha256:…` | Fija por contenido (la mejor) |
| Ruta local o binario del repo | Revisar el código en el repo |
| URL remota (`https://…`) | Servidor de terceros: revisar quién lo opera y qué datos recibe |

## Pasos
1. Encuentra los archivos de configuración del repo.
2. Léelos como JSON o YAML, sin ejecutar nada.
3. Clasifica cada servidor con la tabla.
4. Propón el arreglo reproducible: la versión **que el equipo ya revisó**, no «la última de hoy».
   Para Docker, el digest `sha256`.
5. Entrega un informe acotado: servidor, archivo, forma actual, clasificación y arreglo.

## Errores comunes
- Llamar «vulnerabilidad» a toda versión móvil: es un riesgo de reproducibilidad, no una falla
  demostrada.
- Fijar la última versión sin revisarla: congela lo que haya, bueno o malo.
- Ampliar la revisión a otras carpetas sin avisar.
- Además de la versión, revisa los permisos que pide: variables de entorno con secretos,
  carpetas que monta y red a la que accede.
