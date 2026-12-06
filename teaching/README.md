# Battleship Lab

Ten two-hour beginner Python lessons for a small K–12 group. Learners control a ship object from the first lesson, then compose fleets, model a match, connect two players and test the rules.

## Debug in VS Code

Open this folder, install the recommended Python extensions, and select a Python 3.13 environment. Install once with `python -m pip install -e .`. Open `playground/day01.py` and press **F5**. Set a breakpoint on the assignment inside `PracticeShip.__init__` to inspect the position. Use **Current playground · teacher answer** for the reference run.

## Setup

Give each learner the `teaching/` directory. Open that directory in the editor and in a terminal. Use Python 3.13.

```bash
python3.13 -m venv .venv
source .venv/bin/activate
python -m pip install -e .
```

On Windows, activate with `.venv\Scripts\activate`. From the full Battleship Go repository, install the course with `python -m pip install -e ./teaching`.

Students open the day's file in `playground/`, fill its TODOs in order and save before running. For example, run Day 3 with `python -m teaching.playground.day03`. Teachers add `--answer` to run the same scene with completed code.

## Course materials

| Day | Topic | Materials |
|---|---|---|
| 1 | Data and operations | [Playground](playground/day01.py) · [Lesson](lessons/day01/README.md) · [Slides](slides/day01.html) · [Teacher guide](slides/day01_teacher.md) |
| 2 | Data structures | [Playground](playground/day02.py) · [Lesson](lessons/day02/README.md) · [Slides](slides/day02.html) · [Teacher guide](slides/day02_teacher.md) |
| 3 | Classes and inheritance | [Playground](playground/day03.py) · [Lesson](lessons/day03/README.md) · [Slides](slides/day03.html) · [Teacher guide](slides/day03_teacher.md) |
| 4 | Object composition | [Playground](playground/day04.py) · [Lesson](lessons/day04/README.md) · [Slides](slides/day04.html) · [Teacher guide](slides/day04_teacher.md) |
| 5 | Encapsulation | [Playground](playground/day05.py) · [Lesson](lessons/day05/README.md) · [Slides](slides/day05.html) · [Teacher guide](slides/day05_teacher.md) |
| 6 | State machines | [Playground](playground/day06.py) · [Lesson](lessons/day06/README.md) · [Slides](slides/day06.html) · [Teacher guide](slides/day06_teacher.md) |
| 7 | Algorithms | [Playground](playground/day07.py) · [Lesson](lessons/day07/README.md) · [Slides](slides/day07.html) · [Teacher guide](slides/day07_teacher.md) |
| 8 | Serialization | [Playground](playground/day08.py) · [Lesson](lessons/day08/README.md) · [Slides](slides/day08.html) · [Teacher guide](slides/day08_teacher.md) |
| 9 | Interfaces | [Playground](playground/day09.py) · [Lesson](lessons/day09/README.md) · [Slides](slides/day09.html) · [Teacher guide](slides/day09_teacher.md) |
| 10 | Testing | [Playground](playground/day10.py) · [Lesson](lessons/day10/README.md) · [Slides](slides/day10.html) · [Teacher guide](slides/day10_teacher.md) |

Keep the slides folder together. Open a deck in a browser. The arrow keys change slides, **N** opens speaker notes, **O** opens the overview and **F** toggles full screen.

## Finished teaching game

Run `python -m teaching.game` to play the computer. Place Carrier, Cruiser and Scout (4, 3 and 2 cells) on the left board. Select ships with **1/2/3**, rotate with **R** and click **Ready** to lock the fleet. **Random fleet** and **Clear** are also available. Fire at the right board when it is your turn.

A hit earns 10 points, sinking adds 50 and victory adds 100. Sinking all three ships earns 340 points. A repeat leaves both score and turn unchanged. In multiplayer, both captains vote to rematch and the starting captain alternates between rounds.

For multiplayer, run the following in separate terminals.

```bash
python -m teaching.server
python -m teaching.game --connect 127.0.0.1 --name Alice
python -m teaching.game --connect 127.0.0.1 --name Bob
```

For LAN play, start the server with `--host 0.0.0.0` and have students connect to the host's classroom address. The game uses port 65432. The Day 8 radio room uses port 65433.

## Read the reference implementation

- [Ship](ship.py) knows its own position, dimensions and direction. Cruiser calls the base constructor with its fixed dimensions.
- [Board](board.py) contains ships and owns placement and shot history.
- [Match](match.py) manages two players, readiness, turns, victory and rematch.
- [LocalSession](session.py) and [Connection](network.py) offer the same game actions to the screen. The [server](server.py) owns the multiplayer match.
- [BoardView](board_view.py) and [Window](window.py) draw results and process Pygame events.

Prepare before class with `python -m unittest discover -s tests -v` from the course directory, or `python -m unittest discover -s teaching/tests -v` from the full repository. Use `python -m teaching.game --smoke` to render one frame. See the [week two teaching notes](week02.md) for partner work.

## Asset credits

The water tiles come from [Water+ by ninjikin](https://ninjikin.itch.io/water). Ship art comes from the [Sea Warfare set](https://opengameart.org/content/sea-warfare-set-ships-and-more).
