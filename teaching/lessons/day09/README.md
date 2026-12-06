# Day 9 · Interfaces

Send the same commands to local and remote sessions. Both sessions expose ready and attack. The local session calls a match in this program. The remote session sends the command to the server.

## Edit and run

Open [day09.py](../../playground/day09.py). This is the file you edit today.

```bash
python -m teaching.playground.day09
```

| TODO | Edit | What you should see |
|---|---|---|
| A | Call ready on the supplied session from lock_fleet. | The fleet is submitted in either mode. |
| B | Call attack from fire. | The terminal prints the result for the same target in either mode. |

### Two remote sessions

Start `python -m teaching.server` in a separate terminal, then run both clients with different names.

```bash
python -m teaching.playground.day09 --connect 127.0.0.1 --name Alice
python -m teaching.playground.day09 --connect 127.0.0.1 --name Bob
```

Both students lock their fleet and fire once. Both terminals print the result for `(3, 4)`.

## Explain what happened

Where do the rules run in solo and in multiplayer?

## Teacher demonstrations

- [01_try_local_commands](increments/01_try_local_commands.py)
- [02_try_remote_commands](increments/02_try_remote_commands.py)

Launch the complete game with `python -m teaching.game`.
