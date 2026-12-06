# Day 4 · Object composition

Fit a fleet onto a board. A Board contains Ship objects. Each Ship knows its cells. The Board can compare those cells with occupied cells and board limits.

## Edit and run

Open [day04.py](../../playground/day04.py). This is the file you edit today.

```bash
python -m teaching.playground.day04
```

| TODO | Edit | What you should see |
|---|---|---|
| A | Inside can_place, collect the cells belonging to the other ships. | Moving a ship may reuse its own former cells. |
| B | Check every proposed cell for bounds and overlap. | The edge and overlap moves return False. The free move returns True. |


## Explain what happened

Which object knows the dimensions of one ship? Which object checks overlap?

## Teacher demonstrations

- [01_board_has_ships](increments/01_board_has_ships.py)
- [02_check_the_edge](increments/02_check_the_edge.py)
- [03_share_the_harbor](increments/03_share_the_harbor.py)
