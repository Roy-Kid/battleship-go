# Day 10 teacher guide · Testing

**Classroom question.** Make a prediction. Catch a bug. Prove the fix.

Start with the known assertion failure in 02_find_a_bug.py. Prepare a saved fleet for a quick test win. In any multiplayer demonstration close both clients before opening a fresh room.

Open the complete checkpoint file with the class. Its game definitions are included above the experiment. Point to the relevant definition, follow the object being created and then run the marked edit. The shared window and rendering support the experiment.

## Two-hour plan

| Minutes | Pages | Activity |
|---|---:|---|
| 0–10 | 1 | Play the reference result and predict one action. |
| 10–25 | 2–4 | Warm-up, worked example and mission map. |
| 25–45 | 5 | Task A. Predict, edit, run and compare. |
| 45–70 | 6–7 | Task B. Predict, edit, run and trace the reason. |
| 70–80 | 8 | Ten-minute break. |
| 80–100 | 9 | Task C. Apply the idea to the bigger result. |
| 100–110 | 10–11 | Partner challenge and debugging. |
| 110–120 | 12 | Individual show-and-tell. |

## What to listen for

- **Task A.** The first shot reports hit. The mistaken expectation raises AssertionError. Restoring hit prints PASS.
- **Task B.** The supplied bug prints actual count 2 and fails. After the edit it prints actual count 1 and passes.
- **Task C.** The first vote keeps the match finished. The second returns it to placement. All three supplied checks pass.
- **Partner challenge.** Rejected actions preserve the prior board and turn. A win shows 340 points. In multiplayer the room returns to placement after both votes.
- **Individual check.** Show one change and the check that proved it works. Explain the initial state, action and expected result.

Collect two predictions before opening the answer on each slide.
Ask students to show the changed line and the effect before moving on.
## Check the full game

```bash
python check_game.py
python 03_play_battleship.py
```

Task B starts with an intentional assertion failure in its exercise file. The game and the final
check suite use the working board rules. Apply the two-line reorder and run the exercise again.

For multiplayer, run `python server.py` and two copies of the game with
`--connect 127.0.0.1 --name Gold` and `--connect 127.0.0.1 --name Blue`.

[Open the deck](day10.html) · [Files and exact edits](../days/day10/increments/README.md)
