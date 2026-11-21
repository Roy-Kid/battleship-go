# Day 9 · One game, two kinds of opponent

**Interfaces.** An interface describes the operations code can use and what it gives back. LocalSession and Connection offer the game the same ready(), attack() and state interface.

Keep the full `teaching/` folder in your workspace. Open a terminal inside this lesson's increments folder. Python 3.13 and Pygame 2.6.1. Install with `python -m pip install -r requirements.txt`.
The game definitions used by each checkpoint are included in that file. Read the definitions above the runnable experiment, then follow the EDIT and READ comments. Each file keeps its own version as the lessons progress. The course supplies the window and drawing code.

Keep a working copy. For each edit, predict the change, save, then run again.
The EDIT and READ comments locate the same code if your line numbers change.

```bash
python 01_try_local_commands.py
```

## Slide and code map

| Task | Slide | File and line | Change or action | Expected result |
|---|---|---|---|---|
| A | 5 | [01_try_local_commands.py](01_try_local_commands.py) · 367 | Change target = (0, 0) to target = (4, 1). | The key is '4,1'. The result depends on the random fleet. A valid shot passes the turn, so My turn now prints False. |
| B | 6 | [02_try_remote_commands.py](02_try_remote_commands.py) · 303 | Change target = (0, 0) to target = (9, 9). Run two clients with distinct names and keep both open until both reports arrive. | The water shot at (9, 9) returns miss. The original target at (0, 0) returns hit. Each client waits for its turn. |
| C | 9 | [03_play_battleship.py](03_play_battleship.py) · 457 | Change the caption in run(caption='Battleship Lab') to your team name. Play once in solo, then start two graphical clients with --connect. | Placement, Ready and the attack click work the same way. In multiplayer, the other window displays the corresponding incoming marker. |

## Two clients

Use three terminals in this directory. Keep the server running in the first.

```bash
python server.py
python 02_try_remote_commands.py --name Gold
python 02_try_remote_commands.py --name Blue
```

Keep both clients open until both shot reports appear. Then press Enter in both. For the graphical version, keep the server and start two new clients.

```bash
python 03_play_battleship.py --connect 127.0.0.1 --name Gold
python 03_play_battleship.py --connect 127.0.0.1 --name Blue
```

Click Random fleet and Ready in both windows. The current player fires on the right board.
To use two computers, set the host to `0.0.0.0` on the server and use its classroom IP in
`--host` for the text clients or `--connect` for the graphical clients. Default port is 65432.

## Partner challenge

Ask your partner to fire while your turn banner is lit. Then take your turn and compare your target marker with their incoming marker.

## Show what you learned

Trace a click through the session to Match and back to the screen. Say where Match runs in each mode.

[Open the English slides](../../../slides/day09.html) · [Teacher guide](../../../slides/day09_teacher.md)
