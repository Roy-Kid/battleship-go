# Day 5 · Encapsulation

Ask the board what a shot did. Board.receive_shot validates the target and updates the history. Its shot_result method classifies a new target using the ship cells and previous shots.

## Edit and run

Open [day05.py](../../playground/day05.py). This is the file you edit today.

```bash
python -m teaching.playground.day05
```

| TODO | Edit | What you should see |
|---|---|---|
| A | Find a ship covering the target. Return miss when there is none. | A shot at open water reports miss. |
| B | Count the current cell when deciding whether the ship just sank. | The Scout reports hit, then sunk. The repeated target is rejected. |


## Explain what happened

Why should the interface ask the board instead of editing its shot history?

## Teacher demonstrations

- [01_read_the_result](increments/01_read_the_result.py)
- [02_try_a_repeat](increments/02_try_a_repeat.py)
- [03_sink_the_scout](increments/03_sink_the_scout.py)
