# Day 3 · Classes and inheritance · Teacher guide

Give two ships independent orders. A class groups attributes and methods. Each instance has its own attributes. A subclass can reuse initialization and behavior from its parent.

Before class, run `python -m teaching.playground.day03 --answer`. Open [the playground](../playground/day03.py), [the task map](../lessons/day03/README.md) and [the slides](day03.html).

| Minutes | Activity |
|---|---|
| 0–10 | Demo the reference result and collect predictions. |
| 10–25 | Trace the example below with the class. |
| 25–55 | Ask students to fill their first TODO, run it and report the result. |
| 55–65 | Break. |
| 65–100 | Complete the remaining TODOs in pairs. Switch driver and observer. |
| 100–120 | Have learners show one edit and explain one observed result. |

```python
class Cruiser(Ship):
    def __init__(self, x, y, vertical=False):
        super().__init__('Cruiser', x, y, 1, 3, vertical)
```

## Expected observations

- **A** Each object remembers its own values.
- **B** Only the ship receiving the rotate command changes direction.
- **C** Cruiser gets its fixed size and inherits rotate().

Ask the class. What does self mean in scout.rotate()? What does Cruiser inherit?
