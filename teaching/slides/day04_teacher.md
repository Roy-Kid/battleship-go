# Day 4 · Object composition · Teacher guide

Fit a fleet onto a board. A Board contains Ship objects. Each Ship knows its cells. The Board can compare those cells with occupied cells and board limits.

Before class, run `python -m teaching.playground.day04 --answer`. Open [the playground](../playground/day04.py), [the task map](../lessons/day04/README.md) and [the slides](day04.html).

| Minutes | Activity |
|---|---|
| 0–10 | Demo the reference result and collect predictions. |
| 10–25 | Trace the example below with the class. |
| 25–55 | Ask students to fill their first TODO, run it and report the result. |
| 55–65 | Break. |
| 65–100 | Complete the remaining TODOs in pairs. Switch driver and observer. |
| 100–120 | Have learners show one edit and explain one observed result. |

```python
board.place(Cruiser(6, 2, True))
board.place(Scout(4, 1))
board.place(Scout(9, 1))
```

## Expected observations

- **A** Moving a ship may reuse its own former cells.
- **B** The edge and overlap moves return False. The free move returns True.

Ask the class. Which object knows the dimensions of one ship? Which object checks overlap?
