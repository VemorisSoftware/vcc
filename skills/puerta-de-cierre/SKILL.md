---
name: puerta-de-cierre
description: "ES: Puerta antes de declarar algo terminado: detecta excusas que cortan el trabajo («dejo las pruebas para después», «ese error ya estaba»), exige evidencia real de que pasó la verificación y que lo aprendido quede guardado. Úsalo al final de cualquier tarea compleja, antes de decir «listo». EN: Gate before declaring work done: catches rationalizations that cut work short («I'll add tests later», «that bug was already there»), requires real evidence that verification passed and that learnings are saved. Use at the end of any complex task, before saying «done»."
---

# Puerta de cierre

El código puede funcionar y aun así el trabajo no estar terminado. Esta puerta se pasa **antes** de
decir «listo».

## 1. Excusas que no pasan
Si vas a escribir algo de esto, para y resuélvelo o dilo como pendiente explícito:

| Excusa | Qué hacer |
|---|---|
| «Dejo las pruebas para después» | Escríbelas ahora o deja el pendiente con nombre |
| «Ese error ya estaba» | Demuéstralo (`git stash` y correr en la versión anterior) |
| «Debería funcionar» | Córrelo y muestra la salida |
| «Es un caso raro» | Di cuál es y por qué no importa, o cúbrelo |
| «Lo desactivé temporalmente» | Reactívalo o explica por qué y hasta cuándo |
| «Funciona en mi máquina» | Prueba como lo corre el CI |

## 2. Evidencia de verificación
Lo que pide `bucle-verificacion` o `listo-para-pr`, con la salida real pegada o resumida: build,
pruebas y lint en verde. Sin salida no hay ✓.

## 3. Lo aprendido queda guardado
Si en la tarea se descubrió algo que va a volver a importar (un comando que falla de cierta forma,
una regla del proyecto, una trampa de la API), guárdalo con `/aprender` antes de cerrar.

## 4. Lo que queda
Una lista corta y honesta de lo que no se hizo, lo que quedó sin verificar y los riesgos conocidos.
Si no queda nada, dilo.

## Formato del cierre
```
Hecho: <qué cambió, en una o dos líneas>
Verificado: <comandos y resultado>
Aprendido: <lo guardado con /aprender, o «nada nuevo»>
Pendiente: <lista o «nada»>
```
