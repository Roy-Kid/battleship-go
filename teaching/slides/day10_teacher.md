# Day 10 · Testing · Teacher guide

Reproduce a counting bug and prove the fix. A regression check records the intended behavior. The shot count must describe accepted shots, including when a request fails.

Before class, run `python -m teaching.playground.day10 --answer`. Open [the playground](../playground/day10.py), [the task map](../lessons/day10/README.md) and [the slides](day10.html).

| Minutes | Activity |
|---|---|
| 0–10 | Demo the reference result and collect predictions. |
| 10–25 | Trace the example below with the class. |
| 25–55 | Ask students to fill their first TODO, run it and report the result. |
| 55–65 | Break. |
| 65–100 | Complete the remaining TODOs in pairs. Switch driver and observer. |
| 100–120 | Have learners show one edit and explain one observed result. |

```python
assert actual == 1, f'Expected 1 shot, got {actual}'
```

## Expected observations

- **A** The board rejects the repeat, but the assertion sees a count of two.
- **B** The count is one and the program prints PASS.

Ask the class. Which line is skipped when receive_shot raises an exception?

### Final demo

After the assertion passes, run `python -m teaching.game` and demonstrate the related rule in a match.
