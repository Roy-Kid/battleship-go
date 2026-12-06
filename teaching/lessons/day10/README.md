# Day 10 · Testing

Reproduce a counting bug and prove the fix. A regression check records the intended behavior. The shot count must describe accepted shots, including when a request fails.

## Edit and run

Open [day10.py](../../playground/day10.py). This is the file you edit today.

```bash
python -m teaching.playground.day10
```

| TODO | Edit | What you should see |
|---|---|---|
| A | Add the assertion first. Run with the supplied bug. | The board rejects the repeat, but the assertion sees a count of two. |
| B | Update the count only after receive_shot succeeds. | The count is one and the program prints PASS. |

### Final demo

After the assertion passes, run `python -m teaching.game` and demonstrate the related rule in a match.

## Explain what happened

Which line is skipped when receive_shot raises an exception?

## Teacher demonstrations

- [01_predict_a_result](increments/01_predict_a_result.py)
- [02_find_a_bug](increments/02_find_a_bug.py)
- [check_game](increments/check_game.py)

Launch the complete game with `python -m teaching.game`.
