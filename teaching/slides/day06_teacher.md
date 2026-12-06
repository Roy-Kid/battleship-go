# Day 6 · State machines · Teacher guide

Follow a match from placement to a winner. A match only accepts actions that make sense in its current phase. During battle a valid shot ends the current turn.

Before class, run `python -m teaching.playground.day06 --answer`. Open [the playground](../playground/day06.py), [the task map](../lessons/day06/README.md) and [the slides](day06.html).

| Minutes | Activity |
|---|---|
| 0–10 | Demo the reference result and collect predictions. |
| 10–25 | Trace the example below with the class. |
| 25–55 | Ask students to fill their first TODO, run it and report the result. |
| 55–65 | Break. |
| 65–100 | Complete the remaining TODOs in pairs. Switch driver and observer. |
| 100–120 | Have learners show one edit and explain one observed result. |

```python
match.ready('a', fleet)
match.ready('b', fleet)
match.attack('a', 0, 0)
```

## Expected observations

- **A** One ready fleet leaves the match in placement.
- **B** The first shot passes the turn to Bob. The last hit finishes the match at 340 points.

Ask the class. Predict the phase after one ready fleet, and the turn after Alice fires.
