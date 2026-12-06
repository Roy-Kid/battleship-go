# Day 8 · Serialization · Teacher guide

Send coordinates as a JSON message. json.dumps turns Python data into text. json.loads turns that text back into Python data.

Before class, run `python -m teaching.playground.day08 --answer`. Open [the playground](../playground/day08.py), [the task map](../lessons/day08/README.md) and [the slides](day08.html).

| Minutes | Activity |
|---|---|
| 0–10 | Demo the reference result and collect predictions. |
| 10–25 | Trace the example below with the class. |
| 25–55 | Ask students to fill their first TODO, run it and report the result. |
| 55–65 | Break. |
| 65–100 | Complete the remaining TODOs in pairs. Switch driver and observer. |
| 100–120 | Have learners show one edit and explain one observed result. |

```python
message = {'action': 'attack', 'name': 'Alice', 'x': 3, 'y': 4}
print(json.dumps(message))
```

## Expected observations

- **A** The terminal prints a JSON object.
- **B** The terminal prints (3, 4). Two radio participants see the same coordinates.

Ask the class. Which fields will the receiver need to show the same target?

### Partner radio

Start `python -m teaching.lessons.day08.radio` in a separate terminal. Start the listener first.

```bash
python -m teaching.playground.day08 --connect 127.0.0.1 --name Bob --listen
python -m teaching.playground.day08 --connect 127.0.0.1 --name Alice
```

The listener waits for one shot. Both students should see coordinates `(3, 4)`.
