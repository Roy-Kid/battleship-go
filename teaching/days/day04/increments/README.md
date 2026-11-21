# Day 4 · Make room in the harbor!

**Object composition.** An object can contain other objects. A Board holds a collection of Ship objects and checks every candidate against the grid and the ships already placed.

Keep the full `teaching/` folder in your workspace. Open a terminal inside this lesson's increments folder. Python 3.13 and Pygame 2.6.1. Install with `python -m pip install -r requirements.txt`.
The game definitions used by each checkpoint are included in that file. Read the definitions above the runnable experiment, then follow the EDIT and READ comments. Each file keeps its own version as the lessons progress. The course supplies the window and drawing code.

Keep a working copy. For each edit, predict the change, save, then run again.
The EDIT and READ comments locate the same code if your line numbers change.

```bash
python 01_board_has_ships.py
python 02_check_the_edge.py
python 03_share_the_harbor.py
```

## Slide and code map

| Task | Slide | File and line | Change or action | Expected result |
|---|---|---|---|---|
| A | 5 | [01_board_has_ships.py](01_board_has_ships.py) · 70 | Remove the # before board.place(Ship('Cruiser', 6, 2, vertical=True)). | One board holds two ships. The panel lists Scout and Cruiser. |
| B | 6 | [02_check_the_edge.py](02_check_the_edge.py) · 70 | Change target = (9, 1) to target = (8, 1). | The new Scout covers (8, 1) and (9, 1). A start at (9, 1) would need column 10. |
| C | 9 | [03_share_the_harbor.py](03_share_the_harbor.py) · 71 | Change chosen = 'Scout' to chosen = 'Cruiser'. Run and check the selection. Then press 1 and try (5, 2), followed by (4, 5). | The first overlaps Cruiser at (6, 2). The second succeeds, giving Scout (4, 5) and (5, 5). |


## Partner challenge

Press 2 and find the last row where a vertical Cruiser can start in column 6. Then try starting one row lower.

## Show what you learned

Explain what the Ship can calculate by itself and what the Board checks before accepting a placement.

[Open the English slides](../../../slides/day04.html) · [Teacher guide](../../../slides/day04_teacher.md)
