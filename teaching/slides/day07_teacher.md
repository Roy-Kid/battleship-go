# Day 7 · Algorithms · Teacher guide

Pick an untried target for the computer. Start with all cells. Discard cells in the set of previous targets. Choose from the candidates that remain.

Before class, run `python -m teaching.playground.day07 --answer`. Open [the playground](../playground/day07.py), [the task map](../lessons/day07/README.md) and [the slides](day07.html).

| Minutes | Activity |
|---|---|
| 0–10 | Demo the reference result and collect predictions. |
| 10–25 | Trace the example below with the class. |
| 25–55 | Ask students to fill their first TODO, run it and report the result. |
| 55–65 | Break. |
| 65–100 | Complete the remaining TODOs in pairs. Switch driver and observer. |
| 100–120 | Have learners show one edit and explain one observed result. |

```python
tried = {(0, 0), (1, 0)}
cell = opponent.choose_target(tried)
```

## Expected observations

- **A** Previously tried cells are absent from the list.
- **B** Three different targets print, and the game opens with this opponent.

Ask the class. What happens if you choose before filtering?
