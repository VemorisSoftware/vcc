---
description: "EN: Saves a work checkpoint: a local commit of what is done (no push) and a note of where it stands, so you can roll back. ES: igual que /punto-control."
---

# /checkpoint

1. Show `git status` and the diff summary.
2. If some files should not go in (secrets, debug output, binaries), warn and leave them out.
3. Make a **local** commit with the message `checkpoint: <what was achieved>`. **Do not push.**
4. Write in `.vcc/sesion.md` what works, what is missing and the commit hash.
5. Remind how to go back: `git reset --hard <hash>` (destructive: only if the user asks).
