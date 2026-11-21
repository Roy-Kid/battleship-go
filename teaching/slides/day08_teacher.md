# Day 8 teacher guide · Serialization

**Classroom question.** Can another computer decode your target?

Use three terminals. From increments run python server.py, then python 03_radio_a_partner.py --name Scout and the same command with --name Cruiser. Keep traffic local or use the documented LAN settings. With no connection, act out A and B with partners handing over JSON text.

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

- **Task A.** The JSON text reads {"action": "attack", "x": 6, "y": 2}. The final printed type is str.
- **Task B.** The decoded target is (8, 2) and the decoded x type is int.
- **Task C.** When both are connected, the sender sees ACK and the partner sees SIGNAL for the same coordinate. Type 6 2 again to repeat the exchange.
- **Partner challenge.** The other client should see Båt*Scout and (9, 0) intact. The name and coordinates occupy their own fields.
- **Individual check.** Point to the Python command, the JSON text and the recovered coordinate. Name which function converts each way.

Collect two predictions before opening the answer on each slide.
Ask students to show the changed line and the effect before moving on.
## Radio room

Use three terminals in this directory. Start the server first.

```bash
python server.py
python 03_radio_a_partner.py --name Scout
python 03_radio_a_partner.py --name Cruiser
```

Wait for both clients. Type `6 2` in Scout's terminal. Scout sees ACK and Cruiser sees SIGNAL.
Type `q` to leave a client. For another computer, start the server with
`--host 0.0.0.0` and add `--host SERVER_IP` to each client command.
The default port is 65433. For a single acknowledgement, run
`python 03_radio_a_partner.py --name Scout --once 6 2` while the server is running.

With no network, hand the JSON text from task A to a partner, use that exact text in task B and explain the coordinate recovered.

[Open the deck](day08.html) · [Files and exact edits](../days/day08/increments/README.md)
