---
description: "EN: Measures test coverage, finds important untested code and proposes the missing tests. ES: igual que /cobertura."
---

# /coverage

1. Run the tests with coverage using the project's tool (`vitest --coverage`, `pytest --cov`, `cargo llvm-cov`, `go test -cover`, etc.).
2. Rank uncovered files by **risk**, not percentage: money, permissions, data and business logic first.
3. For the top five, propose concrete tests (name and case) following the `analista-pruebas-pr` agent.
4. If the user asks, write them and measure again. Show before and after.
