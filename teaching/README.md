# Battleship Lab

An English Python course for a small K–12 group, designed for ten two-hour lessons. Each lesson opens with the result students will build. They predict what a small change will do, edit a few lines and check it on the board or in the terminal.

## Course materials

| Day | Main idea | Reference result | Classroom materials |
|---|---|---|---|
| 1 | Data and operations | Draw, rotate and scale a ship | [Tasks](days/day01/increments/README.md) · [Slides](slides/day01.html) · [Teacher guide](slides/day01_teacher.md) |
| 2 | Data structures | Use tuples, dictionaries and lists to control two ships | [Tasks](days/day02/increments/README.md) · [Slides](slides/day02.html) · [Teacher guide](slides/day02_teacher.md) |
| 3 | Classes and objects | Give two Ship objects independent orders | [Tasks](days/day03/increments/README.md) · [Slides](slides/day03.html) · [Teacher guide](slides/day03_teacher.md) |
| 4 | Object composition | Place a fleet on a shared Board | [Tasks](days/day04/increments/README.md) · [Slides](slides/day04.html) · [Teacher guide](slides/day04_teacher.md) |
| 5 | Encapsulation | Ask the Board for a hit, miss or sunk result | [Tasks](days/day05/increments/README.md) · [Slides](slides/day05.html) · [Teacher guide](slides/day05_teacher.md) |
| 6 | State machines | Take turns and finish a Match | [Tasks](days/day06/increments/README.md) · [Slides](slides/day06.html) · [Teacher guide](slides/day06_teacher.md) |
| 7 | Algorithms | Play a computer opponent that picks untried cells | [Tasks](days/day07/increments/README.md) · [Slides](slides/day07.html) · [Teacher guide](slides/day07_teacher.md) |
| 8 | Serialization | Exchange JSON shot coordinates with a teammate | [Tasks](days/day08/increments/README.md) · [Slides](slides/day08.html) · [Teacher guide](slides/day08_teacher.md) |
| 9 | Interfaces | Use the same game screen for solo and multiplayer | [Tasks](days/day09/increments/README.md) · [Slides](slides/day09.html) · [Teacher guide](slides/day09_teacher.md) |
| 10 | Testing | Reproduce a bug, prove the fix and demo the completed game | [Tasks](days/day10/increments/README.md) · [Slides](slides/day10.html) · [Teacher guide](slides/day10_teacher.md) |

Open any HTML deck in a browser and keep the whole `slides/` directory together. Use arrows to change slides, **N** for speaker notes, **O** for the overview and **F** for full screen. Decks work offline. Open **Check your guess** after students have shared a prediction.

Give each learner a copy of the full `teaching/` folder. Keep its directory structure for the shared window, drawing support and assets. Each increment contains its own game definitions so students can read and change the code they are running. Open the relevant day folder and run `python starter.py` or `python main.py`. The named checkpoints run directly from `increments/`. Follow each task map for the exact file, edit and expected result. Days 8–9 include the server commands. [Days 6–10 teaching plan](week02.md)

## Setup

From the repository root, use Python 3.13 and Pygame 2.6.1.

```bash
python3.13 -m venv .venv
source .venv/bin/activate
python -m pip install --only-binary=:all: -r teaching/requirements.txt
python teaching/refactored/main.py
```

On Windows, activate with `.venv\Scripts\activate`. The Day 8 terminal lab uses only the standard library.

## Play the completed game

Place Carrier, Cruiser and Scout, with lengths 4, 3 and 2. Click on the left board to place a ship, use **1/2/3** to select it, and **R** to rotate before placing. Click **Ready** to lock the fleet. **Random fleet** and **Clear** help set up another layout. During battle, fire at the right board. Each valid shot ends the turn, including a hit. A repeated target leaves the turn and score as they were. A hit earns 10 points, a sinking adds 50 and victory adds 100. Sinking the full fleet gives the winner 340 points. Accuracy is the percentage of valid shots that hit.

The default opponent is the computer. For multiplayer, run each command in its own terminal using the same Python environment.

```bash
python teaching/refactored/server.py
python teaching/refactored/main.py --connect 127.0.0.1 --name Alice
python teaching/refactored/main.py --connect 127.0.0.1 --name Bob
```

For LAN play, start the server with `--host 0.0.0.0` and replace `127.0.0.1` with the server computer's classroom IP on both clients. Use the same port on all computers. The game defaults to **65432**. The Day 8 radio lab uses **65433**. The game server hosts one room for two players. Both vote to rematch, and the first player alternates each round. After a disconnect, close both clients and reconnect.

## How the objects fit together

| Code | Responsibility |
|---|---|
| [Ship](refactored/ship.py) | Knows its starting cell, direction and occupied cells. |
| [Board](refactored/board.py) | Holds ships, accepts valid moves and records incoming shots. |
| [Match](refactored/match.py) | Manages two players, their boards, readiness, turns, victory and rematch. |
| [ComputerOpponent](refactored/opponent.py) | Chooses an untried target. |
| [Window](window.py) | Opens Pygame, loads the shared assets, polls events and displays each frame. |
| [BoardView](board_view.py) and [Lab](lab.py) | Render the board and markers for the game and the guided experiments. |
| [Game](refactored/game.py) | Draws the latest view and sends actions through the current session. |
| [LocalSession](refactored/session.py) and [Connection](refactored/network.py) | Offer the same operations to the screen. LocalSession runs Match locally. Connection sends JSON to the server. |
| [GameServer](refactored/server.py) | Runs one authoritative Match for both connected clients. |

## Prepare before class

```bash
python -m unittest discover -s teaching/tests -v
python teaching/days/day10/increments/check_game.py
python teaching/refactored/main.py --smoke
```

For a live rehearsal, place a fleet and verify the shot markers, repeat behavior and end-of-round score. Connect two clients, finish a match, vote for a rematch from both clients and check the disconnect screen. Try the LAN on the actual classroom computers before class.

## Assets

The sea comes from [Water+ by ninjikin](https://ninjikin.itch.io/water). Ships come from the [Sea Warfare set](https://opengameart.org/content/sea-warfare-set-ships-and-more). Keep these credits when sharing the projects.
