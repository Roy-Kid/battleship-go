# Day 3 · Give your ships orders!

**Classes and objects.** A class defines the data and actions an object can have. Each Ship object has its own name, position and direction. Object-oriented programming groups that data with the methods that use it.

Keep the full `teaching/` folder in your workspace. Open a terminal inside this lesson's increments folder. Python 3.13 and Pygame 2.6.1. Install with `python -m pip install -r requirements.txt`.
The game definitions used by each checkpoint are included in that file. Read the definitions above the runnable experiment, then follow the EDIT and READ comments. Each file keeps its own version as the lessons progress. The course supplies the window and drawing code.

Keep a working copy. For each edit, predict the change, save, then run again.
The EDIT and READ comments locate the same code if your line numbers change.

```bash
python 01_make_a_ship.py
python 02_give_an_order.py
python 03_command_two_ships.py
```

## Slide and code map

| Task | Slide | File and line | Change or action | Expected result |
|---|---|---|---|---|
| A | 5 | [01_make_a_ship.py](01_make_a_ship.py) · 30 | Change Ship('Scout', 4, 1) to Ship('Scout', 2, 3). | The two cells become (2, 3) and (3, 3). The name and direction stay the same. |
| B | 6 | [02_give_an_order.py](02_give_an_order.py) · 34 | Remove the # before scout.rotate() and keep the line indented inside main(). | The anchor stays at (4, 1) and the second cell becomes (4, 2). Press R to rotate back. |
| C | 9 | [03_command_two_ships.py](03_command_two_ships.py) · 36 | Change selected = 0 to selected = 1. Run again and press R once. | Cruiser is gold. It turns to (6, 2), (7, 2), (8, 2). Scout still covers (4, 1) and (5, 1). |


## Partner challenge

Press 1, then R. Ask a partner to predict all five occupied cells before you run that order.

## Show what you learned

Point to the class, one object, an attribute and one method call. Explain what self refers to during that call.

[Open the English slides](../../../slides/day03.html) · [Teacher guide](../../../slides/day03_teacher.md)
