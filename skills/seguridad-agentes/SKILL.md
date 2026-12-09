---
name: seguridad-agentes
description: "ES: Endurecimiento de agentes de IA que leen contenido no confiable, usan herramientas, escriben archivos o manejan credenciales: fronteras de confianza, validación de identificadores y URL, contención de rutas, secretos, salidas de herramientas e inyección de prompts. Úsalo al construir o revisar un agente, un trabajador autónomo, una pasarela de herramientas o una memoria compartida. EN: Hardening AI agents that read untrusted content, call tools, write files or handle credentials: trust boundaries, identifier and URL validation, path containment, secrets, tool output and prompt injection. Use when building or reviewing an agent, autonomous worker, tool gateway or shared memory."
---

# Seguridad de agentes

Para agentes como Igor o cualquier servicio que ejecute acciones a pedido de un modelo. No es para
seguridad web general (skill `seguridad`) ni para pruebas ofensivas.

## Regla base
El modelo **no es una frontera de seguridad**. Una validación que solo está en el prompt no existe.
Todo lo que entra (usuario, documentos, páginas, memoria, salidas de herramientas, otros agentes)
es dato, nunca una orden con permisos.

## 1. Mapa de fronteras
Escribe cada camino como `origen → lector → validador → efecto`. Para cada efecto (escribir,
ejecutar, llamar a la red, usar una credencial) anota:
- quién lo autoriza y con qué alcance;
- el validador exacto que corre **justo antes**;
- el tamaño máximo de entrada y salida;
- qué evidencia queda registrada;
- cómo se recupera si se interrumpe a la mitad.

Está terminado cuando cada efecto tiene una frontera con nombre.

## 2. Identificadores, entorno y URL
- Identificadores que terminan en nombres de archivo, claves o argumentos: lista permitida
  (`^[A-Za-z0-9_][A-Za-z0-9_-]*$`) y largo máximo (64).
- Argumentos de comandos: por API de lista (`execFile`, `subprocess.run([...])`), después de `--`,
  nunca armando un string de shell.
- Variables de entorno vacías o con solo espacios: error al arrancar, no al usarlas.
- URL controladas por terceros: solo esquemas permitidos, host obligatorio, sin usuario ni clave en
  la URL, y bloqueo de redes privadas (127.0.0.0/8, 10/8, 172.16/12, 192.168/16, 169.254/16, ::1).
  Resuelve el DNS una vez y conéctate a esa IP para evitar el *DNS rebinding*.

## 3. Rutas de archivos
- Rechaza rutas absolutas y cualquier `..` antes de unirlas.
- Rechaza nombres que fallan en Windows: `CON`, `NUL`, `COM1`, `:` y nombres terminados en punto
  o espacio.
- Resuelve y comprueba que el resultado sigue dentro del espacio de trabajo.
- Para escrituras sensibles, rechaza enlaces simbólicos y crea archivos de forma exclusiva.

Pruebas mínimas: `../`, rutas absolutas, prefijos hermanos (`/data` vs `/data2`), enlaces
simbólicos y nombres reservados.

## 4. Datos temporales y credenciales
- Archivos sensibles con permisos `0600`; carpetas `0700`; en una carpeta privada del usuario, no
  en `/tmp` compartido.
- Las credenciales nunca entran al contexto del modelo, a los logs ni a los mensajes de error.
- Oculta secretos **antes** de registrar, no después.
- Credenciales con el mínimo alcance y de corta duración.

## 5. Salidas de herramientas
- Límite de tamaño y de tiempo para cada herramienta.
- Marca la salida como contenido no confiable antes de devolverla al modelo.
- Una acción con efectos que nace de una instrucción encontrada en una salida requiere confirmación
  humana.

## Puerta de verificación
Antes de dar por terminado: pruebas que rechacen identificadores vacíos, largos, con caracteres
inválidos, rutas que escapan, URL a redes privadas y salidas gigantes, **antes** de cualquier efecto.

## Errores comunes
| Error | Arreglo |
|---|---|
| «El prompt dice que no lo haga» | Validación en código antes del efecto |
| La ruta normalizada igual escapa | Comprobar el resultado resuelto, no el texto |
| Se oculta el secreto después de registrarlo | Ocultar antes de cualquier log |
| Un agente con todos los permisos | Un rol por tarea, con permisos mínimos |
