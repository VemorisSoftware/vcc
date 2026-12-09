---
name: servidores-mcp
description: "ES: Construir servidores MCP propios con el SDK oficial (TypeScript o Python): herramientas, recursos y prompts, validación con esquemas, transporte stdio o HTTP, autenticación y pruebas. Úsalo al crear un servidor MCP para Igor, Claude Code o una app propia. EN: Building your own MCP servers with the official SDK (TypeScript or Python): tools, resources and prompts, schema validation, stdio or HTTP transport, authentication and tests. Use when creating an MCP server for Igor, Claude Code or your own app."
---

# Servidores MCP

Revisa la documentación oficial actual del SDK antes de escribir (agente `buscador-documentacion`):
la API cambia seguido.

## Conceptos
| Pieza | Para qué |
|---|---|
| Herramienta (tool) | Una acción que el modelo puede pedir (con parámetros) |
| Recurso (resource) | Datos que el cliente puede leer (archivos, registros) |
| Prompt | Una plantilla de pedido que el usuario elige |

## Transporte
- **stdio:** el cliente arranca el servidor como proceso local. Para herramientas en la propia
  máquina. Nunca escribas en `stdout` algo que no sea el protocolo: los logs van a `stderr`.
- **HTTP (Streamable HTTP):** servidor remoto, varios clientes. Necesita autenticación (OAuth o
  token), HTTPS y límites de uso.

## Herramientas bien hechas
- Parámetros validados con esquema (Zod en TypeScript, Pydantic en Python).
- Descripciones que dicen cuándo usarla (skill `herramientas-de-agentes`).
- Errores que explican qué hacer.
- Resultados cortos y estructurados.

## Seguridad
- Mínimo privilegio: el servidor accede solo a lo que necesita.
- Acciones con efectos (escribir, pagar, enviar, borrar): confirmación o modo de prueba.
- Secretos por variables de entorno, nunca en el código ni en la respuesta.
- Todo lo que llega es dato no confiable (skill `seguridad-agentes`).

## Probar
- Con el inspector oficial de MCP antes de conectarlo a un cliente.
- Pruebas automáticas de cada herramienta: casos válidos, inválidos y errores.

## Publicar
Versión fija en la configuración de quien lo use (skill `revision-mcp`), README con qué hace, qué
permisos pide y cómo instalarlo.
