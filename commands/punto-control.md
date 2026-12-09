---
description: "ES: Guarda un punto de control del trabajo: commit local de lo hecho (sin push) y nota de dónde quedó, para poder volver atrás. EN: Saves a work checkpoint: a local commit of what is done (no push) and a note of where it stands, so you can roll back."
---

# /punto-control

1. Muestra `git status` y el resumen del diff.
2. Si hay archivos que no deberían entrar (secretos, depuración, binarios), avisa y no los incluyas.
3. Haz un commit **local** con el mensaje `punto de control: <qué se logró>`. **No hagas push.**
4. Anota en `.vcc/sesion.md` qué funciona, qué falta y el hash del commit.
5. Recuerda cómo volver: `git reset --hard <hash>` (destructivo: solo si el usuario lo pide).
