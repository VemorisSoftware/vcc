# Cambios

## 0.9.0 — 2026-12-09
- **Agentes e IA (tanda 2 de ECC):** 20 skills nuevas en español que reúnen unas 28 de ECC: `auditoria-agentes` (12 capas), `comparar-agentes`, `herramientas-de-agentes`, `depurar-agentes`, `autoevaluacion`, `ingenieria-agentica`, `bucles-autonomos`, `aprendizaje-continuo`, `consejo`, `costos-llm`, `presupuesto-contexto`, `mejorar-prompts`, `busqueda-iterativa`, `trabajo-en-paralelo`, `evaluaciones`, `orquestar-plan`, `doble-revision`, `servidores-mcp`, `regex-o-llm` e `investigacion-profunda`. VCC pasa de 41 a 61 skills.

## 0.8.0 — 2026-12-09
- **18 comandos nuevos en español e inglés** (de 15 a 33): `/nueva-funcion`, `/requisitos`, `/cobertura`, `/puerta-calidad`, `/revisar-pr`, `/revisar-issue`, `/actualizar-docs`, `/iniciar-proyecto`, `/punto-control`, `/bucle`, `/construir-app`, `/evaluar`, `/aparte`, `/crear-skill`, `/auditar-produccion`, `/perimetro`, `/diagnosticar-red` y `/abrir-codigo`, cada uno con su versión en inglés. Inspirados en los comandos de ECC (MIT) y conectados a las skills y agentes de VCC.

## 0.7.0 — 2026-12-09
- **26 agentes nuevos en VCC base** (adaptados de ECC, en español): calidad (`cazador-fallos-silenciosos`, `simplificador`, `analista-tipos`, `analista-pruebas-pr`, `analista-comentarios`, `revisor-commits`), entender código (`explorador-codigo`, `extractor-especificaciones`, `buscador-documentacion`), agentes (`evaluador-agentes`, `operador-bucles`, `optimizador-arnes`, `planificador-gan`, `generador-gan`, `evaluador-gan`, `revisor-rag`, `analista-conversaciones`), trabajo (`jefe-de-gabinete`), redes (`arquitecto-redes`, `diagnosticador-redes`, `revisor-config-red`, `arquitecto-homelab`), código abierto (`preparador-fork`, `saneador-opensource`, `empaquetador-opensource`) y `revisor-ruby`.
- VCC base pasa de 18 a 44 agentes; con VCC Extra son 108.

## 0.6.0 — 2026-12-09
- **Seguridad y calidad (tanda 1 de ECC):** 10 skills nuevas en español: `perimetro-web` (auditoría OWASP 2025 pasiva), `modo-cuidado`, `seguridad-agentes`, `revision-mcp`, `auditoria-produccion`, `hechos-antes-de-editar`, `bucle-verificacion`, `impacto-cambios`, `buscar-antes-de-construir` y `puerta-de-cierre`.
- **`seguridad` ampliada:** XSS, CSRF, límites de uso, exposición de datos, pagos y webhooks, dependencias, pruebas de seguridad y una guía de nube (`seguridad/nube.md`).
- **Avisos de terceros** en `AVISO-TERCEROS.md` (ECC y youtube-agent-skill, ambos MIT).

## 0.5.0 — 2026-12-09
- **YouTube:** skill `youtube` con 11 tareas para llevar un canal (guion con gancho puntuado, título y miniatura, retención, cortes de edición, Shorts, capítulos, SEO, comentarios, plan semanal, auditoría y tendencias del nicho), con guías en español y 6 herramientas en Python que entienden español e inglés. Adaptada de youtube-agent-skill de Jake Schincariol (MIT); el aviso está en `skills/youtube/AVISO-TERCEROS.md`.
- **Exportar:** `/exportar` ahora copia la carpeta completa de cada skill (guías y herramientas incluidas), no solo el `SKILL.md`.

## 0.4.0 — 2026-11-25
- **VCC Extra:** segundo plugin opcional con 64 agentes especialistas (`/plugin install vcc-extra@vcc`). Con VCC suman 82 agentes.
- Primera versión pública.

## 0.3.0 — 2026-11-24
- **C-Forge:** skill `c-forge`, agente `revisor-cforge`, reglas y `cforge check` automático en la revisión final.
- **Más lenguajes:** revisores y skills de Python, Rust, Go, Java/Kotlin, PHP/Laravel y Flutter; Vue en el revisor de TypeScript; skill de Cloudflare Workers.
- **Negocio y contenido:** skills de lanzamiento y marketing, inversionistas, SEO, redes sociales y video.
- **Aprendizaje automático:** VCC detecta comandos que fallan seguido entre sesiones y lo avisa al iniciar.
- **Costos:** costo en la barra de estado, registro local por sesión y `/costos`.
- **Escáner de configuración** de Claude Code (permisos, hooks, MCP, secretos, inyecciones) en `/escanear-seguridad`.
- **Segunda opinión** con Codex o Gemini CLI (`/segunda-opinion`).
- **Reglas por lenguaje** para el CLAUDE.md (`/reglas`).
- **Exportar** a Cursor, Codex y Gemini CLI (`/exportar`).

## 0.2.0 — 2026-11-24
- 11 agentes, 15 skills y 11 comandos (en español e inglés), escritos por Vemoris Software.
- Memoria por proyecto en `.vcc/`: `/aprender`, aprendizajes al iniciar sesión y foto automática del estado antes de compactar y al cerrar.
- Hooks automáticos: formateo con las herramientas del proyecto, revisión final (restos de depuración y errores de TypeScript) y notificaciones de escritorio.
- Barra de estado con modelo, carpeta, rama y perfil (`/barra-estado`).
- Hooks de seguridad para comandos y archivos, con perfiles `minimo` / `estandar` / `estricto` y mensajes en español o inglés.
- Sin red, sin telemetría y sin dependencias.
