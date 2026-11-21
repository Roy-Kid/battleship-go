# Day 10 · Can your partner break it?

**Testing.** A test starts from known data, performs an action and checks an expected outcome. An assertion fails when the actual result differs from the expectation.

Keep the full `teaching/` folder in your workspace. Open a terminal inside this lesson's increments folder. Python 3.13 and Pygame 2.6.1. Install with `python -m pip install -r requirements.txt`.
The game definitions used by each checkpoint are included in that file. Read the definitions above the runnable experiment, then follow the EDIT and READ comments. Each file keeps its own version as the lessons progress. The course supplies the window and drawing code.

Keep a working copy. For each edit, predict the change, save, then run again.
The EDIT and READ comments locate the same code if your line numbers change.

```bash
python 01_predict_a_result.py
python 02_find_a_bug.py  # first run should display the bug
python check_game.py
python 03_play_battleship.py
```

## Slide and code map

| Task | Slide | File and line | Change or action | Expected result |
|---|---|---|---|---|
| A | 5 | [01_predict_a_result.py](01_predict_a_result.py) · 168 | Change expected = 'hit' to expected = 'sunk'. Read the error, then restore 'hit'. | The first shot reports hit. The mistaken expectation raises AssertionError. Restoring hit prints PASS. |
| B | 6 | [02_find_a_bug.py](02_find_a_bug.py) · 170–171 | Move self.count += 1 from above to below self.board.receive_shot(x, y). | The supplied bug prints actual count 2 and fails. After the edit it prints actual count 1 and passes. |
| C | 9 | [check_game.py](check_game.py) · 57 | Run python check_game.py to check the definitions in 03_play_battleship.py before opening the game. Find READ C in check_game.py and explain the winning score assertion. | The first vote keeps the match finished. The second returns it to placement. All three supplied checks pass. |

## Check the full game

```bash
python check_game.py
python 03_play_battleship.py
```

Task B starts with an intentional assertion failure in its exercise file. The game and the final
check suite use the working board rules. Apply the two-line reorder and run the exercise again.

For multiplayer, run `python server.py` and two copies of the game with
`--connect 127.0.0.1 --name Gold` and `--connect 127.0.0.1 --name Blue`.

## Partner challenge

Swap games. Try a rejected placement, a valid shot, a repeated target on the same turn after it comes back, a win and a rematch. Record what you expected and what happened.

## Show what you learned

Show one change and the check that proved it works. Explain the initial state, action and expected result.

[Open the English slides](../../../slides/day10.html) · [Teacher guide](../../../slides/day10_teacher.md)
