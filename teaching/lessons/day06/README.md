# Day 6 · State machines

Follow a match from placement to a winner. A match only accepts actions that make sense in its current phase. During battle a valid shot ends the current turn.

## Edit and run

Open [day06.py](../../playground/day06.py). This is the file you edit today.

```bash
python -m teaching.playground.day06
```

| TODO | Edit | What you should see |
|---|---|---|
| A | Loop through self.player_ids in next_player. | One ready fleet leaves the match in placement. |
| B | Return the identity other than the current one. | The first shot passes the turn to Bob. The last hit finishes the match at 340 points. |


## Explain what happened

Predict the phase after one ready fleet, and the turn after Alice fires.

## Teacher demonstrations

- [01_lock_two_fleets](increments/01_lock_two_fleets.py)
- [02_pass_the_turn](increments/02_pass_the_turn.py)
- [03_finish_the_match](increments/03_finish_the_match.py)
