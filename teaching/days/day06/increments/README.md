# Day 6 · Whose turn is it?

**State machines.** A state machine names the current state and the events that can change it. Match tracks the phase and which player may act during battle.

Keep the full `teaching/` folder in your workspace. Open a terminal inside this lesson's increments folder. Python 3.13 and Pygame 2.6.1. Install with `python -m pip install -r requirements.txt`.
The game definitions used by each checkpoint are included in that file. Read the definitions above the runnable experiment, then follow the EDIT and READ comments. Each file keeps its own version as the lessons progress. The course supplies the window and drawing code.

Keep a working copy. For each edit, predict the change, save, then run again.
The EDIT and READ comments locate the same code if your line numbers change.

```bash
python 01_lock_two_fleets.py
python 02_pass_the_turn.py
python 03_finish_the_match.py
```

## Slide and code map

| Task | Slide | File and line | Change or action | Expected result |
|---|---|---|---|---|
| A | 5 | [01_lock_two_fleets.py](01_lock_two_fleets.py) · 294 | Remove the # before match.ready('blue', training_fleet()). | The original opens in placement with no turn. The edited version opens in battle with Gold's turn. Pressing Space in the original has the same runtime effect. |
| B | 6 | [02_pass_the_turn.py](02_pass_the_turn.py) · 296 | Change blue_target = (9, 9) to blue_target = (0, 0). Click (0, 0) for Gold, click again, then press Space. | Gold hits and the turn passes to Blue. The second Gold click is blocked. Space gives Blue a hit at (0, 0), then the turn returns to Gold. |
| C | 9 | [03_finish_the_match.py](03_finish_the_match.py) · 295 | Read the default blue_row = 9. Finish one round, then change it to 0 and compare Blue's opening shot. | Gold wins at 340 points. Further clicks cannot change the score. With blue_row = 0, Blue opens at (0, 0) and hits. |


## Partner challenge

Keep blue_row = 9. Miss once, then hit the nine ship cells. Compare the score and the recorded shot count with the perfect run.

## Show what you learned

Name the event that starts battle, the event that ends it and one action that is disallowed in each phase.

[Open the English slides](../../../slides/day06.html) · [Teacher guide](../../../slides/day06_teacher.md)
