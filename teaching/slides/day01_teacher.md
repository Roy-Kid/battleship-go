# Day 1 · Data and operations · Teacher guide

Move a ship by changing its state. Each ShipSprite remembers its own coordinates, dimensions and angle. Calling rotate changes the angle on that instance.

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
first = ShipSprite(200, 180)
second = ShipSprite(400, 180)
first.rotate()
print(first.angle, second.angle)  # 90 0
```

## Expected observations

- **A** The starting location moves. Larger x moves right, and larger y moves down.
- **B** Smaller dimensions draw a smaller sprite.
- **C** Each press applies one quarter-turn.

Ask the class. What happens to the second ship when the first one rotates?
