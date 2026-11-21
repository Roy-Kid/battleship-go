# Day 8 · Send a signal across the sea!

**Serialization.** Serialization turns structured data into a format that can travel or be saved. JSON encodes the shot dictionary as text. Decoding recovers the values at the other end.

Keep the full `teaching/` folder in your workspace. Open a terminal inside this lesson's increments folder. Python 3.13. These terminal experiments use the standard library.
The radio checkpoint includes its message encoding, decoding and Radio class in the same file. Read the command dictionary and follow it through send() to the receiver.

Keep a working copy. For each edit, predict the change, save, then run again.
The EDIT and READ comments locate the same code if your line numbers change.

```bash
python 01_pack_a_shot.py
python 02_read_the_signal.py
```

## Slide and code map

| Task | Slide | File and line | Change or action | Expected result |
|---|---|---|---|---|
| A | 5 | [01_pack_a_shot.py](01_pack_a_shot.py) · 7 | Change x from 4 to 6 and y from 1 to 2 inside command. | The JSON text reads {"action": "attack", "x": 6, "y": 2}. The final printed type is str. |
| B | 6 | [02_read_the_signal.py](02_read_the_signal.py) · 7 | Change 6 to 8 inside signal. Keep the double quotes around the JSON keys. | The decoded target is (8, 2) and the decoded x type is int. |
| C | 9 | [03_radio_a_partner.py](03_radio_a_partner.py) · 75 | Change radio.send(shot(args.name, 4, 1)) to radio.send(shot(args.name, 6, 2)). Start the room and two named clients. | When both are connected, the sender sees ACK and the partner sees SIGNAL for the same coordinate. Type 6 2 again to repeat the exchange. |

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

## Partner challenge

Send the pair (9, 0) using a name such as Båt*Scout. Ask the other client to read back the name and target.

## Show what you learned

Point to the Python command, the JSON text and the recovered coordinate. Name which function converts each way.

[Open the English slides](../../../slides/day08.html) · [Teacher guide](../../../slides/day08_teacher.md)
