# Day 9 · Interfaces · Teacher guide

Send the same commands to local and remote sessions. Both sessions expose ready and attack. The local session calls a match in this program. The remote session sends the command to the server.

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
session.ready(fleet)
session.attack(3, 4)
```

## Expected observations

- **A** The fleet is submitted in either mode.
- **B** The terminal prints the result for the same target in either mode.

Ask the class. Where do the rules run in solo and in multiplayer?

### Two remote sessions

Start `python -m teaching.server` in a separate terminal, then run both clients with different names.

```bash
python -m teaching.playground.day09 --connect 127.0.0.1 --name Alice
python -m teaching.playground.day09 --connect 127.0.0.1 --name Bob
```

Both students lock their fleet and fire once. Both terminals print the result for `(3, 4)`.
