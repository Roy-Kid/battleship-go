# Day 9 teacher guide · Interfaces

**Classroom question.** Can the fire button work the same way in solo and multiplayer?

Reserve one terminal for python server.py. Use two distinct names for text clients with --name and for graphical clients with --connect 127.0.0.1 --name. Close both text clients before starting two graphical clients.

Open the complete checkpoint file with the class. Its game definitions are included above the experiment. Point to the relevant definition, follow the object being created and then run the marked edit. The shared window and rendering support the experiment.

## Two-hour plan

| Minutes | Pages | Activity |
|---|---:|---|
| 0–10 | 1 | Play the reference result and predict one action. |
| 10–25 | 2–4 | Warm-up, worked example and mission map. |
| 25–45 | 5 | Task A. Predict, edit, run and compare. |
| 45–70 | 6–7 | Task B. Predict, edit, run and trace the reason. |
| 70–80 | 8 | Ten-minute break. |
| 80–100 | 9 | Task C. Apply the idea to the bigger result. |
| 100–110 | 10–11 | Partner challenge and debugging. |
| 110–120 | 12 | Individual show-and-tell. |

## What to listen for

- **Task A.** The key is '4,1'. The result depends on the random fleet. A valid shot passes the turn, so My turn now prints False.
- **Task B.** The water shot at (9, 9) returns miss. The original target at (0, 0) returns hit. Each client waits for its turn.
- **Task C.** Placement, Ready and the attack click work the same way. In multiplayer, the other window displays the corresponding incoming marker.
- **Partner challenge.** Only the current player can make a valid attack. After taking the shot, the corresponding marker shows on both windows and the turn changes.
- **Individual check.** Trace a click through the session to Match and back to the screen. Say where Match runs in each mode.

Collect two predictions before opening the answer on each slide.
Ask students to show the changed line and the effect before moving on.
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

[Open the deck](day09.html) · [Files and exact edits](../days/day09/increments/README.md)
