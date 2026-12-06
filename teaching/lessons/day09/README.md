# Day 9 · Interfaces

Give a captain a local or remote session. Captain holds a session. Its deploy_and_fire method coordinates placement, turns and the shot report using the same interface in both game modes.

## Edit and run

Open [day09.py](../../playground/day09.py). This is the file you edit today.

```bash
python -m teaching.playground.day09
```

| TODO | Edit | What you should see |
|---|---|---|
| A | Submit the fleet through self.session and wait for your turn. | The fleet is submitted in either mode. |
| B | Fire at the target, wait for the report and return the shot result. | The terminal prints the result for the same target in either mode. |

### Two remote sessions

Start `python -m teaching.server` in a separate terminal, then run both clients with different names.

```bash
python -m teaching.playground.day09 --connect 127.0.0.1 --name Alice
python -m teaching.playground.day09 --connect 127.0.0.1 --name Bob
```

Both students lock their fleet and fire once. Both terminals print the result for `(3, 4)`.

## Explain what happened

How does changing the session affect where the rules run?

## Teacher demonstrations

- [01_try_local_commands](increments/01_try_local_commands.py)
- [02_try_remote_commands](increments/02_try_remote_commands.py)

Launch the complete game with `python -m teaching.game`.
