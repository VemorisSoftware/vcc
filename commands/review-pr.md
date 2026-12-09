---
description: "EN: Reviews a GitHub pull request by number or link: code, security, tests, silent failures and comments. ES: igual que /revisar-pr."
---

# /review-pr

Argument: PR number or link.

1. Get the diff and description (`gh pr diff`, `gh pr view` or the REST API).
2. Review with the agents that apply: `revisor` (always), `revisor-seguridad` if it touches permissions, data or money, `analista-pruebas-pr`, `cazador-fallos-silenciosos` and the language reviewer.
3. Report findings by severity with file and line, and a verdict: approve, approve with minor changes or request changes.
4. **Do not post comments on GitHub** unless the user asks; hand them over ready to copy.
