# Day 2 · Data structures

Build a fleet from ship objects. A Board stores ships. Each ship knows its position, orientation and occupied cells. Board.place checks whether it fits.

## Edit and run

Open [day02.py](../../playground/day02.py). This is the file you edit today.

```bash
python -m teaching.playground.day02
```

| TODO | Edit | What you should see |
|---|---|---|
| A | Change the coordinate tuple passed to Cruiser. | The Cruiser starts in the new cell. |
| B | Construct a vertical Cruiser and place it on the board. | The same three cells extend down instead of across. |
| C | Construct a Scout and add it using self.place. | The scene shows two ships. |


## Explain what happened

Which object knows the length of the Cruiser? Which object checks where it fits?

## Teacher demonstrations

- [00_scalars](increments/00_scalars.py)
- [01_position](increments/01_position.py)
- [02_ship](increments/02_ship.py)
- [03_fleet](increments/03_fleet.py)
- [data_structures](increments/data_structures.py)
