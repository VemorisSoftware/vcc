---
description: "ES: Desarrollo guiado de una función nueva: entender el código, preguntar, diseñar, esperar aprobación, implementar con pruebas y verificar. EN: Guided new-feature development: understand the code, ask, design, wait for approval, implement with tests and verify."
---

# /nueva-funcion

1. **Pedido:** resume la función, sus criterios de aceptación y lo que no está claro.
2. **Exploración:** usa el agente `explorador-codigo` sobre la zona afectada y `impacto-cambios` si toca varios módulos.
3. **Preguntas:** muestra lo encontrado y haz las preguntas de diseño y casos límite. Espera la respuesta.
4. **Diseño:** usa el agente `arquitecto` para el plan de implementación. **Espera aprobación.**
5. **Implementación:** con pruebas primero cuando aplique (skill `tdd`), en commits pequeños.
6. **Verificación:** skill `bucle-verificacion` hasta que todo pase, y cierre con `puerta-de-cierre`.
