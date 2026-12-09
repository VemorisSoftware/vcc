---
description: "EN: Starts an autonomous loop toward a verifiable goal (for example, all tests green) with round, time and cost limits, following the operador-bucles agent. ES: igual que /bucle."
---

# /loop

Argument: the goal, in words.

1. Turn the goal into a **command that says whether it was met**. Show it and ask for confirmation.
2. Agree on limits: rounds (10 by default), time and cost.
3. Follow the `operador-bucles` agent: a checkpoint per round, progress log and stop on stalls.
4. Forbidden inside the loop: push to `main`, publishing, deleting data or spending money.
5. When done, hand over the summary and the final state of the verification command.
