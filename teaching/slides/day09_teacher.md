# Day 9 · Interfaces · Teacher guide

Give a captain a local or remote session. Captain holds a session. Its deploy_and_fire method coordinates placement, turns and the shot report using the same interface in both game modes.

Before class, run `python -m teaching.playground.day09 --answer`. Open [the playground](../playground/day09.py), [the task map](../lessons/day09/README.md) and [the slides](day09.html).

| Minutes | Activity |
|---|---|
| 0–10 | Demo the reference result and collect predictions. |
| 10–25 | Trace the example below with the class. |
| 25–55 | Ask students to fill their first TODO, run it and report the result. |
| 55–65 | Break. |
| 65–100 | Complete the remaining TODOs in pairs. Switch driver and observer. |
| 100–120 | Have learners show one edit and explain one observed result. |

```python
session = LocalSession("Alice")
captain = Captain(session)
report = captain.deploy_and_fire(Board.random_fleet().ships, (3, 4))
print(report["kind"])
```

## Expected observations

- **A** The fleet is submitted in either mode.
- **B** The terminal prints the result for the same target in either mode.

Ask the class. How does changing the session affect where the rules run?

### Two remote sessions

Start `python -m teaching.server` in a separate terminal, then run both clients with different names.

```bash
python -m teaching.playground.day09 --connect 127.0.0.1 --name Alice
python -m teaching.playground.day09 --connect 127.0.0.1 --name Bob
```

Both students lock their fleet and fire once. Both terminals print the result for `(3, 4)`.
