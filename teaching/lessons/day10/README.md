# Day 10 · Testing

Test the behavior of a shot counter. A RepeatShotTest creates a fresh counter for each test. It fires at the same cell twice and checks the accepted shot count.

## Edit and run

Open [day10.py](../../playground/day10.py). This is the file you edit today.

```bash
python -m teaching.playground.day10
```

| TODO | Edit | What you should see |
|---|---|---|
| A | In test_count, assert that self.counter.count is one. | The board rejects the repeat, but the assertion sees a count of two. |
| B | Update the count after the board accepts the shot. | The count is one and the program prints PASS. |

### Final demo

After the assertion passes, run `python -m teaching.game` and demonstrate the related rule in a match.

## Explain what happened

Which object rejects the repeated shot? Which object checks the count?

## Teacher demonstrations

- [01_predict_a_result](increments/01_predict_a_result.py)
- [02_find_a_bug](increments/02_find_a_bug.py)
- [check_game](increments/check_game.py)

Launch the complete game with `python -m teaching.game`.
