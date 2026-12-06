# Day 2 · Data structures · Teacher guide

Build a fleet from ship objects. A Board stores ships. Each ship knows its position, orientation and occupied cells. Board.place checks whether it fits.

Before class, run `python -m teaching.playground.day02 --answer`. Open [the playground](../playground/day02.py), [the task map](../lessons/day02/README.md) and [the slides](day02.html).

| Minutes | Activity |
|---|---|
| 0–10 | Demo the reference result and collect predictions. |
| 10–25 | Trace the example below with the class. |
| 25–55 | Ask students to fill their first TODO, run it and report the result. |
| 55–65 | Break. |
| 65–100 | Complete the remaining TODOs in pairs. Switch driver and observer. |
| 100–120 | Have learners show one edit and explain one observed result. |

```python
board = Board()
cruiser = Cruiser(3, 2, vertical=True)
board.place(cruiser)
print(cruiser.cells())
```

## Expected observations

- **A** The Cruiser starts in the new cell.
- **B** The same three cells extend down instead of across.
- **C** The scene shows two ships.

Ask the class. Which object knows the length of the Cruiser? Which object checks where it fits?
