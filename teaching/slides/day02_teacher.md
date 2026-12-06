# Day 2 · Data structures · Teacher guide

Describe a fleet with tuples, dictionaries and lists. A tuple can hold a coordinate pair. A dictionary gives names to fields. A list keeps several records together.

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
position = (2, 3)
cruiser = {'position': position, 'length': 3, 'vertical': False}
fleet = [cruiser]
```

## Expected observations

- **A** The Cruiser starts in the new cell.
- **B** The same three cells extend down instead of across.
- **C** The scene shows two ships.

Ask the class. Point out one tuple, one dictionary key and one list item.
