# Day 7 · Teach the computer to aim!

**Algorithms.** An algorithm is a sequence of steps for a task. This opponent makes a candidate list from untried cells, then chooses one candidate.

Keep the full `teaching/` folder in your workspace. Open a terminal inside this lesson's increments folder. Python 3.13 and Pygame 2.6.1. Install with `python -m pip install -r requirements.txt`.
The game definitions used by each checkpoint are included in that file. Read the definitions above the runnable experiment, then follow the EDIT and READ comments. Each file keeps its own version as the lessons progress. The course supplies the window and drawing code.

Keep a working copy. For each edit, predict the change, save, then run again.
The EDIT and READ comments locate the same code if your line numbers change.

```bash
python 01_pick_a_cell.py
python 02_rule_out_repeats.py
python 03_play_the_computer.py
```

## Slide and code map

| Task | Slide | File and line | Change or action | Expected result |
|---|---|---|---|---|
| A | 5 | [01_pick_a_cell.py](01_pick_a_cell.py) · 18 | Replace (4, 4) with (8, 2) in choices. Press Space several times. | The candidate outlines are (0, 0), (2, 3) and (8, 2). The marker never lands at (4, 4). |
| B | 6 | [02_rule_out_repeats.py](02_rule_out_repeats.py) · 36 | Change tried = {(0, 0)} to tried = {(9, 9)}. Press Space three times. | The original water marker is now at (9, 9). Three new picks leave 96 candidates. |
| C | 9 | [03_play_the_computer.py](03_play_the_computer.py) · 344 | Change delay=0.55 to delay=1.2. Click Random fleet, Ready, then fire at the right-hand board. | Enemy turn stays visible until the response. The next incoming marker is at a new cell. Then your turn resumes. |


## Partner challenge

Let the computer fire three times. Write down the incoming cells and check each against the earlier ones.

## Show what you learned

Say the two steps of the targeting algorithm. Explain what information LocalSession gives the opponent.

[Open the English slides](../../../slides/day07.html) · [Teacher guide](../../../slides/day07_teacher.md)
