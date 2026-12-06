# Day 1 · Data and operations · Teacher guide

Move, resize and turn a ship. A variable stores a value. An operation computes a new value from existing values.

Before class, run `python -m teaching.playground.day01 --answer`. Open [the playground](../playground/day01.py), [the task map](../lessons/day01/README.md) and [the slides](day01.html).

| Minutes | Activity |
|---|---|
| 0–10 | Demo the reference result and collect predictions. |
| 10–25 | Trace the example below. Use the interactive Coordinate lab and Drawing order slides. |
| 25–55 | Ask students to fill their first TODO, run it and report the result. |
| 55–65 | Break. |
| 65–100 | Complete the remaining TODOs in pairs. Switch driver and observer. |
| 100–120 | Have learners show one edit and explain one observed result. |

```python
x, y = 200, 180
angle = angle + 90
```

## Expected observations

- **A** The starting location moves. Larger x moves right, and larger y moves down.
- **B** Smaller dimensions draw a smaller sprite.
- **C** Each press applies one quarter-turn.

Ask the class. Which value changes when you press R? Which values change when you press an arrow?
