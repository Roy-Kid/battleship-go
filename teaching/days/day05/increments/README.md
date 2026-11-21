# Day 5 · Hit, splash or sunk?

**Encapsulation.** Encapsulation puts the game data and its update rules in one object. Call Board.receive_shot() to request an attack. The Board checks it, remembers accepted targets and returns a result.

Keep the full `teaching/` folder in your workspace. Open a terminal inside this lesson's increments folder. Python 3.13 and Pygame 2.6.1. Install with `python -m pip install -r requirements.txt`.
The game definitions used by each checkpoint are included in that file. Read the definitions above the runnable experiment, then follow the EDIT and READ comments. Each file keeps its own version as the lessons progress. The course supplies the window and drawing code.

Keep a working copy. For each edit, predict the change, save, then run again.
The EDIT and READ comments locate the same code if your line numbers change.

```bash
python 01_read_the_result.py
python 02_try_a_repeat.py
python 03_sink_the_scout.py
```

## Slide and code map

| Task | Slide | File and line | Change or action | Expected result |
|---|---|---|---|---|
| A | 5 | [01_read_the_result.py](01_read_the_result.py) · 105 | Change target = (0, 0) to target = (4, 1). | The water marker at (0, 0) is replaced in the new run by a red hit marker at (4, 1). |
| B | 6 | [02_try_a_repeat.py](02_try_a_repeat.py) · 106 | Change board.receive_shot(0, 0) to board.receive_shot(0, 1). Click (0, 1), then (1, 1). | It starts at 1, stays at 1 on the repeat, then rises to 2 for the new target. |
| C | 9 | [03_sink_the_scout.py](03_sink_the_scout.py) · 104 | Change vertical=False to vertical=True. Click (4, 1), then (4, 2). | The first shot is a hit. The second sinks Scout. The final total is 2 × 10 + 50 = 70. |


## Partner challenge

In task C, start again and shoot (4, 1), then (4, 1) again, then (4, 2). Record each result.

## Show what you learned

Show the method the click handler calls. Explain which object owns the shot history and how it protects the count.

[Open the English slides](../../../slides/day05.html) · [Teacher guide](../../../slides/day05_teacher.md)
