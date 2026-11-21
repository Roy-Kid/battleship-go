# Day 5 · Hit, splash or sunk?

**Encapsulation.** Encapsulation puts the game data and its update rules in one object. Call Board.receive_shot() to request an attack. The Board checks it, remembers accepted targets and returns a result.

Start with the [incremental task map](increments/README.md) using the
[English slides](../../slides/day05.html) and [teacher guide](../../slides/day05_teacher.md).

Keep this lesson inside the full `teaching/` folder so the shared game code and
assets are available. Run `python starter.py` for the first experiment and
`python main.py` for the finished lesson.
For a setup check, run `python main.py --smoke` to render one frame.
