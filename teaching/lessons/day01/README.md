# Day 1 · Data and operations

Move a ship by changing its state. Each ShipSprite remembers its own coordinates, dimensions and angle. Calling rotate changes the angle on that instance.

## Edit and run

Open [day01.py](../../playground/day01.py). This is the file you edit today.

```bash
python -m teaching.playground.day01
```

| TODO | Edit | What you should see |
|---|---|---|
| A | Change the starting coordinates in PracticeShip.__init__. | The starting location moves. Larger x moves right, and larger y moves down. |
| B | Pass your chosen width and height to the constructor. | Smaller dimensions draw a smaller sprite. |
| C | Increase self.angle by 90 in rotate. Press R twice. | Each press applies one quarter-turn. |


## Explain what happened

What happens to the second ship when the first one rotates?

## Teacher demonstrations

- [01_scene](increments/01_scene.py)
- [02_transform](increments/02_transform.py)
- [03_combined](increments/03_combined.py)
