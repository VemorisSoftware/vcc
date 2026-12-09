---
description: "EN: Prepares a private project for open-source release in three steps: clean copy, secrets and data review, and packaging (README, license, guides). Publishes nothing. ES: igual que /abrir-codigo."
---

# /open-source

1. **Clean copy** with the `preparador-fork` agent (the original is not touched).
2. **Review** with `saneador-opensource`. If the result is FAIL, stop here and show what to rotate and clean.
3. **Packaging** with `empaquetador-opensource`; ask for the license, do not choose it.
4. Hand over the ready folder and the list of changes. Making the repo public is the owner's call.
