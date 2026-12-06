# Day 3 · Classes and inheritance

Give two ships independent orders. A class groups attributes and methods. Each instance has its own attributes. A subclass can reuse initialization and behavior from its parent.

## Edit and run

Open [day03.py](../../playground/day03.py). This is the file you edit today.

```bash
python -m teaching.playground.day03
```

| TODO | Edit | What you should see |
|---|---|---|
| A | Store name, x, y, width, length and vertical on self. | Each object remembers its own values. |
| B | Toggle self.vertical in rotate(). | Only the ship receiving the rotate command changes direction. |
| C | Initialize Cruiser through super(). | Cruiser gets its fixed size and inherits rotate(). |


## Explain what happened

What does self mean in scout.rotate()? What does Cruiser inherit?

## Teacher demonstrations

- [01_make_a_ship](increments/01_make_a_ship.py)
- [02_give_an_order](increments/02_give_an_order.py)
- [03_command_two_ships](increments/03_command_two_ships.py)
