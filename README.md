# Battleship Go

A two-player Pygame game on a 20×20 board. Each player commands five ships.

## Debug in VS Code

Open this folder, install the recommended Python extensions, and select a Python 3.13 environment. Install once with `python -m pip install -e . -e ./teaching`. Open `teaching/playground/day01.py` and press **F5**. Set a breakpoint on the assignment inside `PracticeShip.__init__` to inspect the position. Use **Current playground · teacher answer** for the reference run. Choose **Local two-player game** to launch the server and both clients. Enter different usernames to join.

## Run the game

Use Python 3.13. From the repository root, install the game into a virtual environment.

```bash
python3.13 -m venv .venv
source .venv/bin/activate
python -m pip install -e .
python -m battleship_go.server
```

On Windows, activate the environment with `.venv\Scripts\activate`. Click **Start** in the server window, then run `python -m battleship_go` in each of two terminals. Enter different usernames. The client defaults to `127.0.0.1:65432`. For LAN play, start the server with `--host 0.0.0.0` and enter the server computer's address in each client. Add `--headless` to run the server in the terminal.

Drag your ships and select **Rotate** or press **R** to turn the selected ship. Click **Lock ships** when ready. Both captains lock their fleets before battle. Select **Enemy map** to shoot on your turn. The winner appears after the last enemy ship sinks. Either player can select **New game**.

## Project structure

Ship geometry, board placement and the match state are independent of Pygame. The server owns the match. The client handles input and renders the state visible to its captain. Both use newline-delimited JSON and should come from the same checkout.

Run the original game's tests with `python -m unittest discover -s tests -v`.

## Battleship Lab

The [ten-lesson Python course](teaching/README.md) is a separate installable project under `teaching/`. It has its own three-ship game, exercises, assets and tests.

## Asset credits

The water tiles come from [Water+ by ninjikin](https://ninjikin.itch.io/water). Ship art comes from the [Sea Warfare set](https://opengameart.org/content/sea-warfare-set-ships-and-more).
