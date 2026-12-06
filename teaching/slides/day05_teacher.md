# Day 5 · Encapsulation · Teacher guide

Ask the board what a shot did. Board.receive_shot validates the target and updates the history. Its shot_result method classifies a new target using the ship cells and previous shots.

Before class, run `python -m teaching.playground.day05 --answer`. Open [the playground](../playground/day05.py), [the task map](../lessons/day05/README.md) and [the slides](day05.html).

| Minutes | Activity |
|---|---|
| 0–10 | Demo the reference result and collect predictions. |
| 10–25 | Trace the example below with the class. |
| 25–55 | Ask students to fill their first TODO, run it and report the result. |
| 55–65 | Break. |
| 65–100 | Complete the remaining TODOs in pairs. Switch driver and observer. |
| 100–120 | Have learners show one edit and explain one observed result. |

```python
result = board.receive_shot(4, 4)
print(result['kind'])
```

## Expected observations

- **A** A shot at open water reports miss.
- **B** The Scout reports hit, then sunk. The repeated target is rejected.

Ask the class. Why should the interface ask the board instead of editing its shot history?
